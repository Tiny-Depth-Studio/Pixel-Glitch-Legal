"""Pull every guide text out of the game project into site/data/game.json.

The guide never invents a sentence: topic texts, agent, upgrade, exploit and
achievement names and descriptions all come from the game's own localization
tables (English source + 30 translation tables), and the lists follow the
order of the game's content catalogs. Rerun after a text or content change in
the game, then rebuild the site.

Run:  python site/extract.py [path/to/Pixel-Glitch-Game]
"""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "data", "game.json")
DEFAULT_GAME = os.path.join(os.path.dirname(ROOT), "Pixel-Glitch-Game")

HTML_LANG = {
    "en": "en", "tr": "tr", "fr": "fr", "it": "it", "de": "de", "es": "es", "es_419": "es-419", "pt": "pt-PT",
    "pt_br": "pt-BR", "nl": "nl", "da": "da", "no": "nb", "sv": "sv", "fi": "fi", "pl": "pl", "cs": "cs",
    "hu": "hu", "ro": "ro", "bg": "bg", "el": "el", "ru": "ru", "uk": "uk", "zh_hans": "zh-Hans",
    "zh_hant": "zh-Hant", "ja": "ja", "ko": "ko", "th": "th", "vi": "vi", "id": "id", "ms": "ms", "ar": "ar",
}
RTL = {"ar"}
TAG = re.compile(r"<[^<>]+>")

HEADING_KEYS = [
    "game.guide.title", "game.codex.tab.guide", "game.codex.tab.agents", "game.codex.tab.elites",
    "game.codex.tab.viruses", "game.hud.tab.upgrades", "game.hud.tab.source", "game.hud.source.upgrades",
    "game.panel.achievements.title", "game.panel.leaderboards.title", "ui.settings.privacy_policy",
    "ui.settings.terms_of_service", "ui.settings.tab.language",
]
EXPLOIT_UPGRADE = {
    "packet": "pkt", "injection": "burst", "backdoor": "bd", "worm": "worm", "crit": "crit", "fork": "fork",
    "logic_bomb": "bomb", "chain": "chain", "ddos": "ddos", "laser": "laser", "daemon": "daemon",
    "black_hole": "bh",
}


def catalog(tools, name, folder):
    return tools.catalog_children(os.path.join(tools.CONTENT, name), os.path.join(tools.CONTENT, folder))


def asset(tools, name):
    return io.open(os.path.join(tools.CONTENT, name), encoding="utf-8").read()


def clean(text):
    return TAG.sub("", text).strip()


def main():
    game = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_GAME)
    sys.path.insert(0, os.path.join(game, "Tools", "Localization"))
    sys.path.insert(0, os.path.join(game, "Tools", "Steam"))
    import loclib
    import steam_metadata as tools

    project = loclib.Project()
    english = project.english_map()

    topics = re.findall(r"^  - id: (\w+)$", asset(tools, "GuideConfig.asset"), re.M)
    exploits = re.findall(r"^  - id: (\w+)$", asset(tools, "CodexConfig.asset"), re.M)
    exploits = [entry for entry in exploits if entry in EXPLOIT_UPGRADE]
    agents = [agent for agent in catalog(tools, "AgentCatalog.asset", "Agents")
              if agent.get("isElite") == "0" and agent.get("isInternal") == "0"]
    upgrades = catalog(tools, "UpgradeCatalog.asset", "Upgrades")
    achievements = catalog(tools, "AchievementCatalog.asset", "Achievements")
    leaderboards = catalog(tools, "LeaderboardCatalog.asset", "Leaderboards")
    skills = [key[len("game.agent.skill."):-len(".name")] for key in english
              if key.startswith("game.agent.skill.") and key.endswith(".name")]
    specials = [key[len("game.special."):] for key in english if key.startswith("game.special.")]

    data = {
        "topics": topics,
        "agents": [{"name": agent["nameKey"], "info": agent["infoKey"]} for agent in agents]
                  + [{"name": "game.agent.drone.name", "info": "game.agent.drone.info"},
                     {"name": "game.agent.shield_orb.name", "info": "game.agent.shield_orb.info"}],
        "skills": [{"name": "game.agent.skill.%s.name" % skill, "info": "game.agent.skill.%s.desc" % skill}
                   for skill in skills],
        "specials": ["game.special." + special for special in specials],
        "exploits": [{"name": "game.upgrade.%s.name" % EXPLOIT_UPGRADE[entry],
                      "info": "game.codex.virus.%s.info" % entry} for entry in exploits],
        "run_upgrades": [{"name": upgrade["nameKey"], "info": upgrade["descriptionKey"]}
                         for upgrade in upgrades if upgrade["currency"] == "0"],
        "source_upgrades": [{"name": upgrade["nameKey"], "info": upgrade["descriptionKey"]}
                            for upgrade in upgrades if upgrade["currency"] != "0"],
        "achievements": [{"api": achievement["apiName"], "name": achievement["nameKey"],
                          "info": achievement["descriptionKey"]} for achievement in achievements],
        "leaderboards": [board["nameKey"] for board in leaderboards],
    }

    keys = set(HEADING_KEYS)
    for topic in topics:
        keys.update(("game.guide.%s.name" % topic, "game.guide.%s.body" % topic))
    for group in ("agents", "skills", "exploits", "run_upgrades", "source_upgrades", "achievements"):
        for entry in data[group]:
            keys.update((entry["name"], entry["info"]))
    keys.update(data["specials"])
    keys.update(data["leaderboards"])
    missing = sorted(key for key in keys if key not in english)
    if missing:
        raise SystemExit("missing English text: %s" % ", ".join(missing))

    languages = [{"enum": "English", "code": "en", "name": english["ui.language.english"]}]
    for enum in loclib.languages():
        code = loclib.LANGUAGE_CODES[enum]
        languages.append({"enum": enum, "code": code, "name": english["ui.language." + loclib.snake(enum)]})

    texts = {}
    for language in languages:
        table = english if language["enum"] == "English" else project.translation_map(language["enum"])
        texts[language["code"]] = {key: clean(table.get(key, english[key])) for key in sorted(keys)}
        language["html_lang"] = HTML_LANG[language["code"]]
        language["rtl"] = language["code"] in RTL

    data["languages"] = languages
    data["texts"] = texts
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=1, sort_keys=True)
        handle.write("\n")
    print("game.json: %d languages, %d topics, %d agents, %d exploits, %d+%d upgrades, %d achievements, %d boards"
          % (len(languages), len(topics), len(data["agents"]), len(data["exploits"]), len(data["run_upgrades"]),
             len(data["source_upgrades"]), len(achievements), len(data["leaderboards"])))


if __name__ == "__main__":
    main()
