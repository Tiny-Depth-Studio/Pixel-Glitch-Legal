# Pixel Glitch site

Game site for Pixel Glitch, served by GitHub Pages at https://tiny-depth-studio.github.io/Pixel-Glitch-Legal/
(project page under the studio domain, same layout as `Clicker-Ore-Legal` and `Button-Islands-Legal`).
Shipped game builds open the privacy policy and terms from here, so the address must not move.

The site comes in all 31 languages the game ships. English is `index.html`; every other language is
`<code>/index.html`, and the guides are `player_guide_<code>.html`. A flag menu in the top bar switches language.
The privacy policy and terms stay in English.

Every `.html` file and `assets/site.css` are **generated**; never hand-edit them.

```bash
python site/extract.py [../Pixel-Glitch-Game]   # game texts and content order -> site/data/game.json
python site/store_text.py                       # store description + feature list per language (marketing repo)
python site/steam.py                            # store data, store art and Steam announcements -> site/data/steam.json
python site/build_site.py                       # render every page and assets/site.css
```

## What lives where

| File | Holds |
| --- | --- |
| `site/extract.py` | reads the game project's localization tables (through its `Tools/Localization/loclib.py`) and content catalogs (`Tools/Steam/steam_metadata.py`), writes `site/data/game.json`. |
| `site/data/game.json` | **generated, committed.** Guide topic order, agents, elite skills, exploits, run and Source upgrades, achievements, leaderboards, and every text in all 31 languages. Committed so a build needs no game checkout. |
| `site/store_text.py` | reads the store page text per language from `../Tiny-Depth-Studio-Marketing/PixelGlitch/StoreText/` into `site/data/store_text.json` (**generated, committed**): the landing page's description and feature list. |
| `site/steam.py` | fetches the store data (release date, genres), the store art (header, screenshots, trailer still) and the Steam announcements for app 5792760 into `site/data/steam.json` (**generated, committed**, so a build needs no network). Leaves the file alone if Steam stops answering for the app. |
| `site/build_site.py` | gathers Pixel Glitch's data and renders every page through `site/game_site.py`: the landing pages, `player_guide_<code>.html` (codes as in the game except Latin American Spanish, `es_la` on every studio site, `PAGE_CODE`), `privacy-policy.html`, `terms-of-service.html`, `404.html`. It needs `site/data/steam.json`: the Steam buttons link to the store page, the store art loads from Steam's CDN, and every landing page shows the latest announcements (in English on every language's page: Steam has them in English only). |
| `site/game_site.py` | the page layout of every Tiny Depth Studio game site. The same file in all three `<Game>-Legal` repositories: change it in all three together. |
| `site/i18n.py`, `site/data/i18n/common.json` | languages, dates and the page text every studio site shares, in every language; the same files in all four site repositories. A build fails when a language misses a key, so no page mixes two languages. |
| `site/legal.py` | Privacy Policy and Terms of Service sections and their date. |
| `site/base_style.py` | the studio's base stylesheet, the same file on every Tiny Depth Studio site (layout, type scale, top bar, language menu, hero, buttons, cards, grids, guide, footer). Change it in all four site repositories together. |
| `site/landing_style.py` | the Pixel Glitch theme on top of it (dark terminal look, green accent, light theme by `prefers-color-scheme`). |
| `assets/` | the hero background and logo from the marketing repository's `PixelGlitch/SteamArt`, favicon, achievement icons from `Tools/Steam/AchievementIcons`. |

## Rules

- **The guide never invents a sentence.** Every guide text is the game's own string for that language, so a
  name on the page is the name the player sees. Fix wording in the game's tables, rerun `extract.py`.
- **The legal pages follow the game.** When the game starts collecting something new (a feedback form, an
  online feature, analytics keys), update `site/legal.py` and `UPDATED` in the same change.
- **No JavaScript.** Every page carries a Content-Security-Policy `<meta>`: no script, no forms, no `<base>`,
  images only from this site and Steam's image CDN, styles only from `assets/site.css` (`style-src 'self'`).

## How it stays current

`.github/workflows/steam-refresh.yml` runs twice a day (and on every push that touches `site/`): it runs
`site/steam.py` and `site/build_site.py` and commits the pages and `site/data/steam.json` when anything changed, so a
new Steam announcement reaches the landing page by itself. After a change to the game's texts, `site/legal.py` or the
stylesheets, run the build commands above and push. The header, screenshots and trailer still load from Steam's CDN,
as on `Button-Islands-Legal` and `Clicker-Ore-Legal`, so a new store image reaches the page by itself. Dependabot (`.github/dependabot.yml`)
keeps the workflow actions current.
