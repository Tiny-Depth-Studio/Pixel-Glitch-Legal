"""Render every page of the Pixel Glitch site.

Pages and layout come from site/game_site.py, the same file on every Tiny Depth Studio game site: the landing page in
every game language (index.html for English, <code>/index.html for the others), player_guide_<code>.html (every
sentence from site/data/game.json, which site/extract.py pulls out of the game) and 404.html. The landing text comes
from site/data/store_text.json (the store page text, written by site/store_text.py) and site/data/i18n/. The privacy
policy and terms (site/legal.py) are English only. Never hand-edit the HTML; the next build overwrites it.

site/data/steam.json (written by site/steam.py, committed) holds what comes from Steam: the release date and genres,
the store art (header, screenshots, trailer still; the images stay on Steam's CDN) and the announcements. Steam has
the announcements in English only; every language's landing page shows them as they are, under its own headings.
The hero background (assets/hero.jpg) is the site's own and stays here.

Run:  python site/steam.py && python site/build_site.py
"""
import datetime
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import game_site
import i18n
import legal
import landing_style as style
from i18n import esc

GAME = "Pixel Glitch"
STEAM_APP_ID = 5792760
PLATFORMS = ["windows", "deck"]
PAGE_CODE = {"es_419": "es_la"}
EMAIL = game_site.EMAIL
STUDIO = game_site.STUDIO
SITE_URL = "https://tiny-depth-studio.github.io/Pixel-Glitch-Legal/"
STEAM_IMAGE_HOSTS = [
    "https://shared.akamai.steamstatic.com",
    "https://cdn.akamai.steamstatic.com",
    "https://shared.fastly.steamstatic.com",
    "https://shared.cloudflare.steamstatic.com",
]


def load_steam():
    """Store data, store art and announcements from site/data/steam.json."""
    path = os.path.join(HERE, "data", "steam.json")
    if not os.path.exists(path):
        raise SystemExit("site/data/steam.json is missing: run python site/steam.py first")
    return json.load(io.open(path, encoding="utf-8"))


def media(steam):
    """The trailer (its still, linking to the store page where it plays) and the screenshots, in the store's order."""
    tiles = []
    if steam.get("trailer"):
        tiles.append({"thumb": steam["trailer"]["thumb"], "full": steam["app"]["store_url"], "trailer": True})
    tiles += [{"thumb": shot["thumb"], "full": shot["full"]} for shot in steam.get("screenshots", [])]
    return tiles


def coming_soon(release):
    parsed = game_site.parse_release(release)
    return not (parsed and parsed[0] == "day" and parsed[1] <= datetime.date.today())


def page_code(code):
    """Site language code of a game language. Codes follow the game, except Latin American Spanish, which is es_la
    on every studio site."""
    return PAGE_CODE.get(code, code)


def entries(items, text, css):
    rows = "\n".join("      <dt>%s</dt><dd>%s</dd>" % (esc(text[item["name"]]), esc(text[item["info"]]))
                     for item in items)
    return '<dl class="entries %s">\n%s\n    </dl>' % (css, rows)


def guide_sections(data, text):
    topics = []
    for topic in data["topics"]:
        paragraphs = "".join("<p>%s</p>" % esc(line) for line in text["game.guide.%s.body" % topic].split("\n")
                             if line.strip())
        extra = ""
        if topic == "materials":
            extra = "<ul>%s</ul>" % "".join("<li>%s</li>" % esc(text[key]) for key in data["specials"])
        topics.append('<div class="topic" id="topic-%s"><h3>%s</h3>%s%s</div>'
                      % (topic, esc(text["game.guide.%s.name" % topic]), paragraphs, extra))
    achievements = "\n".join(
        '      <div class="achievement"><img src="assets/achievements/%s.png" alt="" width="48" height="48" '
        'loading="lazy"><div><strong>%s</strong><span>%s</span></div></div>'
        % (item["api"], esc(text[item["name"]]), esc(text[item["info"]])) for item in data["achievements"])
    boards = "".join("<li>%s</li>" % esc(text[key]) for key in data["leaderboards"])
    return [
        {"id": "howto", "title": esc(text["game.codex.tab.guide"]), "html": "\n      ".join(topics)},
        {"id": "agents", "title": esc(text["game.codex.tab.agents"]), "html": entries(data["agents"], text, "agents")},
        {"id": "elites", "title": esc(text["game.codex.tab.elites"]), "html": entries(data["skills"], text, "agents")},
        {"id": "exploits", "title": esc(text["game.codex.tab.viruses"]), "html": entries(data["exploits"], text, "")},
        {"id": "upgrades", "title": esc(text["game.hud.tab.upgrades"]), "html": entries(data["run_upgrades"], text, "")},
        {"id": "source", "title": "%s &middot; %s" % (esc(text["game.hud.tab.source"]), esc(text["game.hud.source.upgrades"])),
         "html": entries(data["source_upgrades"], text, "source")},
        {"id": "achievements", "title": esc(text["game.panel.achievements.title"]),
         "html": '<div class="achievements">\n%s\n    </div>' % achievements},
        {"id": "leaderboards", "title": esc(text["game.panel.leaderboards.title"]),
         "html": '<ul class="boards">%s</ul>' % boards},
    ]


def legal_page(game, name, title, intro, sections):
    blocks = "\n".join(
        '  <section><h2><span class="num">%02d</span>%s</h2>%s</section>'
        % (index, heading, content.format(game=GAME, email=EMAIL).strip())
        for index, (heading, content) in enumerate(sections, 1))
    body = """<main class="wrap narrow doc">
  <a class="kicker" href="index.html">&larr; {game}</a>
  <h1>{title}</h1>
  <p class="updated">Last updated: {updated}</p>
  <p class="intro">{intro}</p>
{blocks}
</main>
""".format(game=GAME, title=title, updated=legal.UPDATED, intro=intro.format(game=GAME), blocks=blocks)
    text = game["site"].text("en")
    _, cta = game_site.store_buttons(game, text)
    nav = [("index.html", text("nav.home")), ("index.html#guide", text("nav.guide")), ("index.html#legal", text("nav.legal"))]
    page = (game_site.head(game, game["site"].language("en"), "%s - %s" % (title, GAME),
                           "%s for %s by %s." % (title, GAME, STUDIO), "", canonical=SITE_URL + name)
            + game_site.topbar(game, text, "index.html", nav, cta, "") + body + game_site.footer(text, ""))
    i18n.write(ROOT, name, page)


def main():
    data = json.load(io.open(os.path.join(HERE, "data", "game.json"), encoding="utf-8"))
    common = json.load(io.open(os.path.join(HERE, "data", "i18n", "common.json"), encoding="utf-8"))
    codes = [language["code"] for language in common["languages"]]
    site = i18n.Site(HERE, codes)
    guide_codes = [page_code(language["code"]) for language in data["languages"]]
    guide_site = i18n.Site(HERE, guide_codes)
    store = "https://store.steampowered.com/app/%d/" % STEAM_APP_ID
    steam = load_steam()
    app = steam["app"]
    if not app.get("header_image"):
        raise SystemExit("site/data/steam.json has no header image")
    news = [{"title": item["title"], "summary": item["excerpt"], "date": item["date"], "url": item["url"], "lang": "en"}
            for item in sorted(steam["news"], key=lambda item: item["date"], reverse=True)]
    game = {
        "name": GAME,
        "slug": "pixel-glitch",
        "root": ROOT,
        "site_url": SITE_URL,
        "site": site,
        "guide_site": guide_site,
        "guide_codes": guide_codes,
        "store": {
            "url": store,
            "live": True,
            "free": bool(app.get("is_free")),
            "coming_soon": coming_soon(app.get("release_date")),
            "release": app.get("release_date", ""),
            "platforms": PLATFORMS,
            "genres": app.get("genres", []),
            "discussions": "https://steamcommunity.com/app/%d/discussions/" % STEAM_APP_ID,
        },
        "header": app["header_image"],
        "hero": "assets/hero.jpg",
        "favicon": "assets/favicon.png",
        "image_hosts": STEAM_IMAGE_HOSTS,
        "chips": ["controller", "cloud"],
        "store_text": json.load(io.open(os.path.join(HERE, "data", "store_text.json"), encoding="utf-8"))["pixel-glitch"],
        "news": {code: news for code in codes},
        "news_hub": "https://steamcommunity.com/app/%d/allnews/" % STEAM_APP_ID,
        "media": media(steam),
    }
    game_site.build(game, style.CSS)
    for language in data["languages"]:
        code = page_code(language["code"])
        text = data["texts"][language["code"]]
        title = text["game.guide.title"]
        page = game_site.guide_page(game, guide_site, code, "%s - %s" % (GAME, title),
                                    game["store_text"].get(code, game["store_text"]["en"])["short"], esc(title), "",
                                    guide_sections(data, text))
        i18n.write(ROOT, "player_guide_%s.html" % code, page)
    legal_page(game, "privacy-policy.html", "Privacy Policy", legal.PRIVACY_INTRO, legal.PRIVACY)
    legal_page(game, "terms-of-service.html", "Terms of Service", legal.TERMS_INTRO, legal.TERMS)
    print("Pixel Glitch (%d news, %d media): %d landing pages, %d guides, privacy, terms, 404"
          % (len(news), len(game["media"]), len(codes), len(guide_codes)))


if __name__ == "__main__":
    main()
