"""Render every page of the Pixel Glitch site.

index.html (landing), player_guide_<code>.html (one per game language, every
sentence from site/data/game.json, which site/extract.py pulls out of the game),
privacy-policy.html and terms-of-service.html (site/legal.py) and 404.html.
Never hand-edit the HTML; the next build overwrites it.

STEAM_APP_ID (5792760) points the buttons at the store page and the community
discussions; None hides them.

Run:  python site/build_site.py
"""
import html
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import legal
import landing_style as style

GAME = "Pixel Glitch"
STEAM_APP_ID = 5792760
PAGE_CODE = {"es_419": "es_la"}
EMAIL = "tinydepthstudio@gmail.com"
STUDIO = "Tiny Depth Studio"
STUDIO_URL = "https://tiny-depth-studio.github.io/"
SITE_URL = "https://tiny-depth-studio.github.io/Pixel-Glitch-Legal/"
YEAR = 2026
DESCRIPTION = ("Fire exploit packets at a perfect pixel city and watch it dissolve into code. Agent programs patch "
               "your damage, hunt your packets and fight back. Upgrade your exploits, break each layer's guardian "
               "and corrupt your way 100 layers deep.")
CSP = ("default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; "
       "upgrade-insecure-requests")
SHOTS = [
    ("01_spread_hud", "Exploit packets spreading through the pixel city"),
    ("02_swarm_hud", "An agent swarm fighting back"),
    ("03_boss_hud", "A layer guardian with its shield orbs"),
    ("04_exploits_hud", "Special exploits tearing through a sector"),
    ("05_swarm_zoom", "Agents up close"),
    ("06_overrun_hud", "The city overrun by agents"),
    ("07_layer_32_hud", "Layer 32"),
    ("08_layer_10_hud", "Layer 10"),
    ("09_melt", "A cleared layer melting into the next"),
    ("10_early_hud", "The first sector of a new run"),
]
FEATURES = [
    ("", "Break a city cell by cell", "Click or hold on open space to fire volleys of bouncing packets. Every cell they hit turns "
     "into glowing code and dissolves into BIT."),
    ("agent", "The system fights back", "17 agent types patch your damage, eat your packets, wall off the city and "
     "steal your BIT, plus elite variants with armor, shields, regeneration and teleporting."),
    ("", "Guardians and 100 layers", "Every layer ends with a guardian boss, and from layer 2 on a clock is ticking. Break "
     "the guardian and the whole layer melts into the next one, with new materials, agents and zones."),
    ("amber", "Exploits, not just numbers", "Worms, Fork Bombs, Chain Lightning, DDoS Rain, Laser Lines, Daemon "
     "Turrets and Black Holes change how your attack works."),
    ("amber", "Reboot and come back stronger", "Trade a run for Source, buy permanent upgrades, pick passives and "
     "grow a Fragment skill tree."),
    ("", "Idle friendly", "Permanent packets, Backdoor auto injection, Daemon Turrets and offline earnings keep the "
     "breach going while you watch or step away."),
]
CHIPS = [("hot", "Windows"), ("", "Steam Deck"), ("", "Full controller support"),
         ("", "31 languages"), ("", "34 achievements"), ("", "Steam Cloud")]

HEAD = """<!DOCTYPE html>
<html lang="{lang}"{dir}>
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{site}assets/header.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="{prefix}assets/favicon.png">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
{extra_head}<style>{css}</style>
</head>
<body>
<div class="topbar">
  <div class="topbar-inner">
    <a class="topbar-brand" href="{prefix}index.html">PIXEL<span>_</span>GLITCH</a>
    <nav class="topbar-nav" aria-label="Sections">{nav}</nav>
    {cta}
  </div>
</div>
"""
FOOT = """<div class="wrap">
  <footer class="site">
    <span>&copy; {year} <a href="{studio_url}">{studio}</a> &middot; <a href="mailto:{email}">{email}</a></span>
    <span><a href="{prefix}privacy-policy.html">{privacy}</a> &middot; <a href="{prefix}terms-of-service.html">{terms}</a></span>
  </footer>
</div>
</body>
</html>
"""


def esc(text):
    return html.escape(text or "", quote=True)


def write(name, text):
    with io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def store_url():
    return "https://store.steampowered.com/app/%d/" % STEAM_APP_ID if STEAM_APP_ID else None


def discussions_url():
    return "https://steamcommunity.com/app/%d/discussions/" % STEAM_APP_ID if STEAM_APP_ID else None


def head(title, description, nav, prefix="", lang="en", rtl=False, extra_head="", csp=CSP):
    return HEAD.format(lang=lang, dir=' dir="rtl"' if rtl else "", csp=csp, title=esc(title),
                       description=esc(description), site=SITE_URL, prefix=prefix, extra_head=extra_head,
                       css=style.CSS, nav=nav, cta=topbar_cta())


def foot(prefix="", privacy="Privacy Policy", terms="Terms of Service"):
    return FOOT.format(year=YEAR, studio_url=STUDIO_URL, studio=STUDIO, email=EMAIL, prefix=prefix,
                       privacy=esc(privacy), terms=esc(terms))


def steam_button(label_live="Wishlist on Steam"):
    url = store_url()
    if url:
        return '<a class="btn" href="%s">%s</a>' % (esc(url), label_live)
    return '<span class="btn soon" aria-disabled="true">Coming soon to Steam</span>'


def topbar_cta():
    url = store_url()
    if url:
        return '<a class="btn sm topbar-cta" href="%s">Wishlist</a>' % esc(url)
    return '<span class="btn sm topbar-cta soon" aria-disabled="true">Coming soon</span>'


def landing(data):
    nav = ('<a href="#features">Features</a><a href="#media">Screenshots</a><a href="#guide">Guide</a>'
           '<a href="#legal">Legal</a>')
    chips = "".join('<span class="chip %s">%s</span>' % (kind, esc(text)) for kind, text in CHIPS)
    features = "\n".join(
        '      <div class="card feature %s"><h3>%s</h3><p>%s</p></div>' % (kind, esc(title), esc(text))
        for kind, title, text in FEATURES)
    shots = "\n".join(
        '      <a class="shot" href="assets/shots/%s.jpg"><img src="assets/shots/%s_thumb.jpg" alt="%s" '
        'width="640" height="360" loading="lazy"></a>' % (name, name, esc(alt)) for name, alt in SHOTS)
    languages = sorted(data["languages"], key=lambda language: (language["code"] != "en", language["name"].casefold()))
    tiles = "\n".join(
        '      <a class="lang-card" href="%s" hreflang="%s" lang="%s"%s>'
        '<span class="lang-code">%s</span><span>%s</span></a>'
        % (guide_page(language), language["html_lang"], language["html_lang"], ' dir="rtl"' if language["rtl"] else "",
           esc(language["html_lang"]), esc(language["name"])) for language in languages)
    discussions = discussions_url()
    community = (' <a class="btn ghost" href="%s">Steam discussions</a>' % esc(discussions)) if discussions else ""
    body = """<header class="hero" id="top">
  <div class="hero-bg" style="background-image:url('assets/hero.jpg')" role="presentation"></div>
  <div class="wrap">
    <a class="kicker" href="{studio_url}">{studio}</a>
    <h1><img class="hero-logo" src="assets/logo.png" alt="{game}" width="1220" height="584"></h1>
    <p class="lede">{description}</p>
    <div class="hero-actions">
      {steam}
      <a class="btn ghost" href="#guide">Read the player guide</a>
    </div>
    <div class="chips">{chips}</div>
  </div>
</header>
<main>
  <section class="block" id="features">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">The breach</span>
        <h2>A perfect simulation. Then you fire.</h2>
        <p class="block-dek">An incremental pixel-destruction game where the city breaks cell by cell, and the system
        sends programs to stop you.</p>
      </div>
      <div class="card-grid">
{features}
      </div>
    </div>
  </section>
  <section class="block" id="media">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">Gallery</span>
        <h2>Inside the simulation</h2>
        <p class="block-dek">{shot_count} screenshots from the game. Select one for the full 1920&times;1080 image.</p>
      </div>
      <div class="media-grid">
{shots}
      </div>
    </div>
  </section>
  <section class="block" id="guide">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">{language_count} languages</span>
        <h2>Player guide</h2>
        <p class="block-dek">How to play, every agent, exploit and upgrade, the Reboot loop, achievements and
        leaderboards. Each page uses the game's own text for that language, so names match what you see in the
        game. Pick yours:</p>
      </div>
      <div class="lang-grid">
{tiles}
      </div>
    </div>
  </section>
  <section class="block" id="legal">
    <div class="wrap">
      <div class="block-head">
        <span class="kicker">Legal &amp; support</span>
        <h2>The small print</h2>
        <p class="block-dek">What data the game handles, the rules for playing it, and how to reach us.</p>
      </div>
      <div class="legal-row">
        <a class="btn ghost" href="privacy-policy.html">Privacy Policy</a>
        <a class="btn ghost" href="terms-of-service.html">Terms of Service</a>
        <a class="btn ghost" href="mailto:{email}">Email support</a>{community}
      </div>
    </div>
  </section>
</main>
""".format(studio_url=STUDIO_URL, studio=STUDIO, game=GAME, description=esc(DESCRIPTION), steam=steam_button(),
           chips=chips, features=features, shots=shots, shot_count=len(SHOTS), tiles=tiles,
           language_count=len(languages), email=EMAIL, community=community)
    write("index.html", head("%s - Incremental pixel destruction" % GAME, DESCRIPTION, nav) + body + foot())


def entries(items, text, css):
    rows = "\n".join("      <dt>%s</dt><dd>%s</dd>" % (esc(text[item["name"]]), esc(text[item["info"]]))
                     for item in items)
    return '    <dl class="entries %s">\n%s\n    </dl>' % (css, rows)


def guide_page(language):
    """File name of a language's guide page. Codes follow the game, except Latin American Spanish, which keeps the
    name Clicker-Ore-Legal uses (es_la), so every game site names its guide pages the same way."""
    return "player_guide_%s.html" % PAGE_CODE.get(language["code"], language["code"])


def guide(data, language):
    code = language["code"]
    text = data["texts"][code]
    title = text["game.guide.title"]
    sections = [
        ("howto", text["game.codex.tab.guide"]),
        ("agents", text["game.codex.tab.agents"]),
        ("elites", text["game.codex.tab.elites"]),
        ("exploits", text["game.codex.tab.viruses"]),
        ("upgrades", text["game.hud.tab.upgrades"]),
        ("source", text["game.hud.tab.source"]),
        ("achievements", text["game.panel.achievements.title"]),
        ("leaderboards", text["game.panel.leaderboards.title"]),
    ]
    nav_inline = "".join('<a href="#%s">%s</a>' % (anchor, esc(label)) for anchor, label in sections)
    topics = []
    for topic in data["topics"]:
        paragraphs = "".join("<p>%s</p>" % esc(line) for line in text["game.guide.%s.body" % topic].split("\n")
                             if line.strip())
        extra = ""
        if topic == "materials":
            extra = "<ul>%s</ul>" % "".join("<li>%s</li>" % esc(text[key]) for key in data["specials"])
        topics.append('    <div class="topic" id="topic-%s"><h3>%s</h3>%s%s</div>'
                      % (topic, esc(text["game.guide.%s.name" % topic]), paragraphs, extra))
    achievements = "\n".join(
        '      <div class="achievement"><img src="assets/achievements/%s.png" alt="" width="48" height="48" '
        'loading="lazy"><div><strong>%s</strong><span>%s</span></div></div>'
        % (item["api"], esc(text[item["name"]]), esc(text[item["info"]])) for item in data["achievements"])
    boards = "".join("<li>%s</li>" % esc(text[key]) for key in data["leaderboards"])
    others = " ".join('<a href="%s" hreflang="%s">%s</a>'
                      % (guide_page(other), other["html_lang"], esc(other["name"]))
                      for other in data["languages"] if other["code"] != code)
    alternates = "".join('<link rel="alternate" hreflang="%s" href="%s%s">\n'
                         % (other["html_lang"], SITE_URL, guide_page(other)) for other in data["languages"])
    body = """<main class="wrap narrow doc">
  <a class="kicker" href="index.html">&larr; {game}</a>
  <h1>{game} &middot; {title}</h1>
  <nav class="guide-nav" aria-label="{title}">{nav}</nav>
  <section id="howto">
    <h2>{howto}</h2>
{topics}
  </section>
  <section id="agents">
    <h2>{agents}</h2>
{agent_list}
  </section>
  <section id="elites">
    <h2>{elites}</h2>
{skill_list}
  </section>
  <section id="exploits">
    <h2>{exploits}</h2>
{exploit_list}
  </section>
  <section id="upgrades">
    <h2>{upgrades}</h2>
{run_list}
  </section>
  <section id="source">
    <h2>{source} &middot; {permanent}</h2>
{source_list}
  </section>
  <section id="achievements">
    <h2>{achievements_title}</h2>
    <div class="achievements">
{achievements}
    </div>
  </section>
  <section id="leaderboards">
    <h2>{leaderboards_title}</h2>
    <ul class="boards">{boards}</ul>
  </section>
  <p class="sources" lang="en" dir="ltr">{language_label}: {others}</p>
</main>
""".format(game=GAME, title=esc(title), nav=nav_inline, howto=esc(sections[0][1]), topics="\n".join(topics),
           agents=esc(sections[1][1]), agent_list=entries(data["agents"], text, "agents"),
           elites=esc(sections[2][1]), skill_list=entries(data["skills"], text, "agents"),
           exploits=esc(sections[3][1]), exploit_list=entries(data["exploits"], text, ""),
           upgrades=esc(sections[4][1]), run_list=entries(data["run_upgrades"], text, ""),
           source=esc(sections[5][1]), permanent=esc(text["game.hud.source.upgrades"]),
           source_list=entries(data["source_upgrades"], text, "source"),
           achievements_title=esc(sections[6][1]), achievements=achievements,
           leaderboards_title=esc(sections[7][1]), boards=boards,
           language_label=esc(text["ui.settings.tab.language"]), others=others)
    page = head("%s - %s" % (GAME, title), DESCRIPTION, '<a href="index.html">Home</a>', lang=language["html_lang"],
                rtl=language["rtl"], extra_head=alternates)
    write(guide_page(language), page + body + foot(privacy=text["ui.settings.privacy_policy"],
                                                             terms=text["ui.settings.terms_of_service"]))


def legal_page(name, title, intro, sections):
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
    write(name, head("%s - %s" % (title, GAME), "%s for %s by %s." % (title, GAME, STUDIO),
                     '<a href="index.html">Home</a><a href="index.html#guide">Guide</a>') + body + foot())


def not_found():
    body = """<header class="hero">
  <div class="wrap">
    <span class="kicker">404 &middot; segmentation fault</span>
    <h1 class="title">Nothing at this address</h1>
    <p class="lede">This page does not exist. It may have moved, or the link was mistyped.</p>
    <div class="hero-actions">
      <a class="btn" href="{site}">Back to {game}</a>
      <a class="btn ghost" href="{site}#guide">Player guide</a>
    </div>
  </div>
</header>
""".format(site=SITE_URL, game=GAME)
    page = head("Page not found - %s" % GAME, DESCRIPTION, "", prefix=SITE_URL,
                extra_head='<meta name="robots" content="noindex">\n')
    write("404.html", page + body + foot(prefix=SITE_URL))


def main():
    data = json.load(io.open(os.path.join(HERE, "data", "game.json"), encoding="utf-8"))
    landing(data)
    for language in data["languages"]:
        guide(data, language)
    legal_page("privacy-policy.html", "Privacy Policy", legal.PRIVACY_INTRO, legal.PRIVACY)
    legal_page("terms-of-service.html", "Terms of Service", legal.TERMS_INTRO, legal.TERMS)
    not_found()
    print("built index, 404, privacy, terms and %d guides" % len(data["languages"]))


if __name__ == "__main__":
    main()
