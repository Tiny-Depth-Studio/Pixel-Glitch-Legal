"""The stylesheet every page shares: the studio's base plus the Pixel Glitch theme.

base_style.py is the same file on every Tiny Depth Studio site (layout, type scale, top bar, hero, buttons, cards,
grids, footer). The theme below gives it the game's dark terminal look: BIT green for actions, agent red for
warnings, bandwidth orange for numbers, monospace headings, scanlines over the hero, sharp corners. A light theme
follows prefers-color-scheme. No web fonts: the pages ship no third-party requests.
"""

from base_style import BASE_CSS

THEME = """
:root {
  --bg: #050b08;
  --bg-soft: #0a140f;
  --card: #0c1912;
  --card-hover: #102117;
  --text: #d8f5e2;
  --text-dim: #8fb89d;
  --text-faint: #5d7f69;
  --accent: #3dff7a;
  --accent-strong: #7dffa6;
  --on-accent: #04110a;
  --agent: #ff4d6d;
  --amber: #ffb347;
  --line: #12261a;
  --line-strong: #1c3a28;
  --font-display: var(--font-mono);
  --radius: 6px;
  --radius-sm: 4px;
  --radius-btn: 4px;
  --radius-chip: 3px;
}
@media (prefers-color-scheme: light) {
  :root {
    --bg: #eef5f0;
    --bg-soft: #e2ece5;
    --card: #f6fbf8;
    --card-hover: #ffffff;
    --text: #0f2418;
    --text-dim: #3f5d4a;
    --text-faint: #6b8574;
    --accent: #0e8a3c;
    --accent-strong: #0a6b2e;
    --on-accent: #ffffff;
    --agent: #c4243f;
    --amber: #a85d00;
    --line: #d6e4da;
    --line-strong: #c3d6c9;
  }
}
::selection { background: var(--accent); color: var(--on-accent); }
h1, h2, h3 { letter-spacing: 0.01em; }
.kicker { font-family: var(--font-mono); }

.topbar-brand { letter-spacing: 0.06em; }
.topbar-brand span { color: var(--accent); }

.btn {
  font-family: var(--font-mono); font-weight: 700; letter-spacing: 0.04em;
  box-shadow: 0 0 24px color-mix(in srgb, var(--accent) 28%, transparent);
}
.btn:hover { background: var(--accent-strong); }
.btn.ghost { background: transparent; color: var(--accent-strong); border-color: var(--line-strong); }
.btn.ghost:hover { background: transparent; color: var(--accent-strong); border-color: var(--accent); }

.hero::after {
  content: ""; position: absolute; inset: 0; z-index: -1; pointer-events: none;
  background:
    repeating-linear-gradient(0deg, rgba(0, 0, 0, 0.18) 0 1px, transparent 1px 3px),
    linear-gradient(180deg, transparent 40%, var(--bg) 100%);
}
.hero-bg { opacity: 0.38; filter: saturate(1.1); }
.hero-logo { width: min(560px, 90%); margin: 0 auto; image-rendering: pixelated; }
.hero h1.title { color: var(--accent); }
.lede { color: var(--text); }
.chip { font-family: var(--font-mono); letter-spacing: 0.05em; }
.chip.hot { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 45%, var(--line-strong)); }

.card.feature h3 { color: var(--accent-strong); }
.card.feature.agent h3 { color: var(--agent); }
.card.feature.amber h3 { color: var(--amber); }
.shot { background: #000; }
.lang-card:hover { border-color: var(--accent); }
.lang-code {
  font-family: var(--font-mono); font-size: 0.72rem; font-weight: 700; color: var(--on-accent); background: var(--accent);
  padding: 0.15rem 0.35rem; border-radius: 2px; min-width: 3.2rem; text-align: center; text-transform: uppercase;
}

.doc a { text-decoration: underline; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--accent-strong) 40%, transparent); }
.doc a:hover { text-decoration-color: var(--accent-strong); }
.doc a.kicker, .doc .guide-nav a { text-decoration: none; }
.doc h1 { font-size: clamp(1.9rem, 5vw, 2.6rem); margin: 0 0 0.4rem; color: var(--accent); }
.doc h2 { font-size: clamp(1.3rem, 3vw, 1.6rem); margin: 0 0 0.6rem; }
.doc h3 { font-size: 1.05rem; margin: 0 0 0.4rem; }
.doc .updated { font-family: var(--font-mono); font-size: 0.82rem; color: var(--text-faint); margin: 0 0 2rem; }
.doc .intro {
  color: var(--text-dim); padding: 1rem 1.2rem; background: var(--card);
  border-left: 3px solid var(--accent); border-radius: 0 6px 6px 0; margin: 0 0 2.4rem;
}
.doc section { margin-bottom: 2rem; padding-bottom: 2rem; border-bottom: 1px solid var(--line); }
.doc section:last-of-type { border-bottom: none; }
.doc section h2 { font-size: 1.35rem; display: flex; gap: 0.7rem; align-items: baseline; color: var(--text); margin-bottom: 1.2rem; }
.doc h2 .num { color: var(--accent); font-size: 0.85rem; font-weight: 400; }
.doc p { margin: 0 0 0.9rem; }
.doc ul { margin: 0.5rem 0 0.9rem; padding-left: 1.3rem; }
.doc li { margin-bottom: 0.45rem; }
.doc strong { color: var(--accent-strong); font-weight: 600; }
.contact {
  background: var(--card); border: 1px solid var(--line-strong); border-radius: 6px; padding: 1rem 1.2rem;
  font-family: var(--font-mono);
}

.guide-nav { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 0 0 2.4rem; }
.guide-nav a {
  font-family: var(--font-mono); font-size: 0.8rem; letter-spacing: 0.05em;
  padding: 0.3rem 0.7rem; border: 1px solid var(--line-strong); border-radius: 3px; color: var(--text-dim);
}
.guide-nav a:hover { color: var(--accent-strong); border-color: var(--accent); }
.topic { margin-bottom: 1.6rem; }
.topic h3 { color: var(--accent-strong); font-size: 1.1rem; }
.topic p { margin: 0 0 0.5rem; }
dl.entries { display: grid; grid-template-columns: minmax(150px, max-content) 1fr; gap: 0.55rem 1.4rem; margin: 0; }
dl.entries dt { font-family: var(--font-mono); font-weight: 700; color: var(--accent-strong); }
dl.entries.agents dt { color: var(--agent); }
dl.entries.source dt { color: var(--amber); }
dl.entries dd { margin: 0; color: var(--text-dim); }
.achievements { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(300px, 100%), 1fr)); gap: 0.6rem; }
.achievement {
  display: flex; gap: 0.8rem; align-items: center; padding: 0.6rem 0.8rem;
  background: var(--card); border: 1px solid var(--line); border-radius: 4px;
}
.achievement img { width: 48px; height: 48px; image-rendering: pixelated; border-radius: 3px; flex: none; }
.achievement strong { display: block; font-family: var(--font-mono); font-size: 0.92rem; color: var(--text); }
.achievement span { color: var(--text-dim); font-size: 0.88rem; }
.boards { margin: 0; padding-left: 1.2rem; }
.sources { color: var(--text-faint); font-size: 0.85rem; margin-top: 2.4rem; }

[dir="rtl"] .doc .intro { border-left: none; border-right: 3px solid var(--accent); border-radius: 6px 0 0 6px; }
[dir="rtl"] .doc ul, [dir="rtl"] .boards { padding-left: 0; padding-right: 1.3rem; }

@media (max-width: 640px) {
  dl.entries { grid-template-columns: 1fr; gap: 0.1rem; }
  dl.entries dd { margin-bottom: 0.7rem; }
}
"""

CSS = BASE_CSS + THEME
