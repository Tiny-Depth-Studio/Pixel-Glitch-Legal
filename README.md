# Pixel Glitch site

Game site for Pixel Glitch, served by GitHub Pages at https://tiny-depth-studio.github.io/Pixel-Glitch-Legal/
(project page under the studio domain, same layout as `Clicker-Ore-Legal` and `Button-Islands-Legal`).
Shipped game builds open the privacy policy and terms from here, so the address must not move.

Every `.html` file in the root is **generated**; never hand-edit it.

```bash
python site/extract.py [../Pixel-Glitch-Game]   # game texts and content order -> site/data/game.json
python site/build_site.py                       # render every page
```

## What lives where

| File | Holds |
| --- | --- |
| `site/extract.py` | reads the game project's localization tables (through its `Tools/Localization/loclib.py`) and content catalogs (`Tools/Steam/steam_metadata.py`), writes `site/data/game.json`. |
| `site/data/game.json` | **generated, committed.** Guide topic order, agents, elite skills, exploits, run and Source upgrades, achievements, leaderboards, and every text in all 31 languages. Committed so a build needs no game checkout. |
| `site/build_site.py` | renders `index.html`, `player_guide_<code>.html` (31; codes as in the game except Latin American Spanish, `es_la` like Clicker Ore's guide, `PAGE_CODE`), `privacy-policy.html`, `terms-of-service.html`, `404.html`. `STEAM_APP_ID` switches the Steam buttons on. |
| `site/legal.py` | Privacy Policy and Terms of Service sections and their date. |
| `site/base_style.py` | the studio's base stylesheet, the same file on every Tiny Depth Studio site (layout, type scale, top bar, hero, buttons, cards, grids, footer). Change it in all four site repositories together. |
| `site/landing_style.py` | the Pixel Glitch theme on top of it (dark terminal look, light theme by `prefers-color-scheme`). |
| `assets/` | images from the marketing repository's `PixelGlitch/SteamArt` (screenshots, hero, logo, header), favicon, achievement icons from `Tools/Steam/AchievementIcons`. |

## Rules

- **The guide never invents a sentence.** Every guide text is the game's own string for that language, so a
  name on the page is the name the player sees. Fix wording in the game's tables, rerun `extract.py`.
- **The legal pages follow the game.** When the game starts collecting something new (a feedback form, an
  online feature, analytics keys), update `site/legal.py` and `UPDATED` in the same change.
- **No JavaScript.** Every page carries a Content-Security-Policy `<meta>`: no script, no forms, no `<base>`,
  images only from this site. `style-src 'unsafe-inline'` only allows the inline stylesheet.

## How it stays current

No scheduled workflow yet: the store page is not public, so there is no Steam data to fetch. After a change to the
game's texts, `site/legal.py` or the stylesheets, run the two commands above and push. Once the store page is public,
this site gets `site/steam.py` and `.github/workflows/steam-refresh.yml` like `Button-Islands-Legal`, and the store art
in `assets/` gives way to Steam's CDN. Dependabot (`.github/dependabot.yml`) keeps the workflow actions current from then on.
