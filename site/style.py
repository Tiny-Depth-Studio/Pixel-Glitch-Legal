"""The one stylesheet every page shares: a dark terminal look in the game's colours.

BIT green for actions, agent red for warnings, bandwidth orange for numbers.
A light theme follows prefers-color-scheme. No web fonts: the pages ship no
third-party requests.
"""

CSS = """
:root {
  --bg: #050b08;
  --bg-elevated: #0a140f;
  --bg-card: #0c1912;
  --text: #d8f5e2;
  --text-dim: #8fb89d;
  --text-faint: #5d7f69;
  --accent: #3dff7a;
  --accent-strong: #7dffa6;
  --agent: #ff4d6d;
  --amber: #ffb347;
  --border: #1c3a28;
  --border-soft: #12261a;
  --mono: "Cascadia Mono", "SF Mono", "JetBrains Mono", Menlo, Consolas, ui-monospace, monospace;
  --sans: system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", "Helvetica Neue", Arial, sans-serif;
}
@media (prefers-color-scheme: light) {
  :root {
    --bg: #eef5f0;
    --bg-elevated: #e2ece5;
    --bg-card: #f6fbf8;
    --text: #0f2418;
    --text-dim: #3f5d4a;
    --text-faint: #6b8574;
    --accent: #0e8a3c;
    --accent-strong: #0a6b2e;
    --agent: #c4243f;
    --amber: #a85d00;
    --border: #c3d6c9;
    --border-soft: #d6e4da;
  }
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--sans);
  font-size: 17px;
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
}
::selection { background: var(--accent); color: #04110a; }
a { color: var(--accent-strong); text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--accent-strong) 40%, transparent); }
a:hover { text-decoration-color: var(--accent-strong); }
a:focus-visible, .btn:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
img { max-width: 100%; height: auto; }
.wrap { width: 100%; max-width: 1120px; margin: 0 auto; padding: 0 1.5rem; }
.narrow { max-width: 760px; }
.kicker {
  display: inline-block;
  font-family: var(--mono);
  text-transform: uppercase;
  letter-spacing: 0.18em;
  font-size: 0.74rem;
  color: var(--accent);
  margin-bottom: 0.7rem;
  text-decoration: none;
}
h1, h2, h3 { font-family: var(--mono); line-height: 1.15; letter-spacing: 0.01em; text-wrap: balance; }
h2 { font-size: clamp(1.5rem, 3.4vw, 2rem); margin: 0 0 0.6rem; }
h3 { font-size: 1.05rem; margin: 0 0 0.4rem; }

.topbar {
  position: sticky; top: 0; z-index: 10;
  background: color-mix(in srgb, var(--bg) 88%, transparent);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border-soft);
}
.topbar-inner { display: flex; align-items: center; gap: 1.2rem; max-width: 1120px; margin: 0 auto; padding: 0.7rem 1.5rem; }
.brand { font-family: var(--mono); font-weight: 700; color: var(--text); text-decoration: none; letter-spacing: 0.06em; }
.brand span { color: var(--accent); }
.topbar nav { display: flex; gap: 1.1rem; margin-left: auto; flex-wrap: wrap; }
.topbar nav a { color: var(--text-dim); text-decoration: none; font-size: 0.9rem; }
.topbar nav a:hover { color: var(--accent-strong); }

.btn {
  display: inline-flex; align-items: center; gap: 0.5rem;
  font-family: var(--mono); font-weight: 700; font-size: 0.95rem; letter-spacing: 0.04em;
  padding: 0.8rem 1.3rem; border-radius: 4px; text-decoration: none;
  background: var(--accent); color: #04110a; border: 1px solid var(--accent);
  box-shadow: 0 0 0 0 transparent, 0 0 24px color-mix(in srgb, var(--accent) 28%, transparent);
}
.btn:hover { background: var(--accent-strong); }
.btn.ghost { background: transparent; color: var(--accent-strong); border-color: var(--border); box-shadow: none; }
.btn.ghost:hover { border-color: var(--accent); }
.btn.muted { background: var(--bg-card); color: var(--text-dim); border-color: var(--border); box-shadow: none; cursor: default; }

.hero { position: relative; overflow: hidden; border-bottom: 1px solid var(--border-soft); }
.hero-bg {
  position: absolute; inset: 0; background-size: cover; background-position: center;
  opacity: 0.38; filter: saturate(1.1);
}
.hero::after {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background:
    repeating-linear-gradient(0deg, rgba(0,0,0,0.18) 0 1px, transparent 1px 3px),
    linear-gradient(180deg, transparent 40%, var(--bg) 100%);
}
.hero .wrap { position: relative; z-index: 1; padding-top: clamp(3rem, 8vw, 6rem); padding-bottom: clamp(3rem, 7vw, 5rem); }
.hero-logo { display: block; width: min(560px, 90%); margin: 0 0 1.4rem -0.6rem; image-rendering: pixelated; }
.hero h1.title { font-size: clamp(2.4rem, 7vw, 4rem); margin: 0 0 1rem; color: var(--accent); }
.lede { font-size: clamp(1.05rem, 2vw, 1.25rem); max-width: 640px; color: var(--text); margin: 0 0 1.8rem; }
.actions { display: flex; flex-wrap: wrap; gap: 0.8rem; margin-bottom: 1.6rem; }
.chips { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.chip {
  font-family: var(--mono); font-size: 0.78rem; letter-spacing: 0.05em;
  padding: 0.25rem 0.6rem; border: 1px solid var(--border); border-radius: 3px; color: var(--text-dim);
  background: color-mix(in srgb, var(--bg-card) 80%, transparent);
}
.chip.hot { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 45%, var(--border)); }

.block { padding: clamp(3rem, 7vw, 5rem) 0; border-bottom: 1px solid var(--border-soft); }
.block-head { max-width: 720px; margin-bottom: 2rem; }
.dek { color: var(--text-dim); margin: 0; }

.features { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem; }
.feature { background: var(--bg-card); border: 1px solid var(--border-soft); border-radius: 6px; padding: 1.2rem 1.3rem; }
.feature h3 { color: var(--accent-strong); }
.feature p { margin: 0; color: var(--text-dim); font-size: 0.96rem; }
.feature.agent h3 { color: var(--agent); }
.feature.amber h3 { color: var(--amber); }

.media-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 0.9rem; }
.shot { display: block; border: 1px solid var(--border); border-radius: 4px; overflow: hidden; background: #000; line-height: 0; }
.shot img { width: 100%; transition: transform 0.25s ease; }
.shot:hover img { transform: scale(1.03); }

.lang-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 0.6rem; }
.lang-card {
  display: flex; align-items: center; gap: 0.7rem; padding: 0.7rem 0.9rem;
  background: var(--bg-card); border: 1px solid var(--border-soft); border-radius: 4px;
  text-decoration: none; color: var(--text);
}
.lang-card:hover { border-color: var(--accent); }
.lang-code {
  font-family: var(--mono); font-size: 0.72rem; font-weight: 700; color: #04110a; background: var(--accent);
  padding: 0.15rem 0.35rem; border-radius: 2px; min-width: 3.2rem; text-align: center; text-transform: uppercase;
}
.legal-row { display: flex; flex-wrap: wrap; gap: 0.8rem; }

footer.site {
  display: flex; flex-wrap: wrap; gap: 0.5rem 1.5rem; justify-content: space-between;
  padding: 2rem 0 3rem; color: var(--text-faint); font-size: 0.86rem;
}
footer.site a { color: var(--text-dim); }

.doc { padding: clamp(2rem, 5vw, 3.5rem) 0 2rem; }
.doc h1 { font-size: clamp(1.9rem, 5vw, 2.6rem); margin: 0 0 0.4rem; color: var(--accent); }
.doc .updated { font-family: var(--mono); font-size: 0.82rem; color: var(--text-faint); margin: 0 0 2rem; }
.doc .intro {
  color: var(--text-dim); padding: 1rem 1.2rem; background: var(--bg-card);
  border-left: 3px solid var(--accent); border-radius: 0 6px 6px 0; margin: 0 0 2.4rem;
}
.doc section { margin-bottom: 2rem; padding-bottom: 2rem; border-bottom: 1px solid var(--border-soft); }
.doc section:last-of-type { border-bottom: none; }
.doc h2 { font-size: 1.35rem; display: flex; gap: 0.7rem; align-items: baseline; color: var(--text); margin-bottom: 1.2rem; }
.doc h2 .num { color: var(--accent); font-size: 0.85rem; font-weight: 400; }
.doc p { margin: 0 0 0.9rem; }
.doc ul { margin: 0.5rem 0 0.9rem; padding-left: 1.3rem; }
.doc li { margin-bottom: 0.45rem; }
.doc strong { color: var(--accent-strong); font-weight: 600; }
.contact {
  background: var(--bg-card); border: 1px solid var(--border); border-radius: 6px; padding: 1rem 1.2rem;
  font-family: var(--mono);
}

.guide-nav { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 0 0 2.4rem; }
.guide-nav a {
  font-family: var(--mono); font-size: 0.8rem; text-decoration: none; letter-spacing: 0.05em;
  padding: 0.3rem 0.7rem; border: 1px solid var(--border); border-radius: 3px; color: var(--text-dim);
}
.guide-nav a:hover { color: var(--accent-strong); border-color: var(--accent); }
.topic { margin-bottom: 1.6rem; }
.topic h3 { color: var(--accent-strong); font-size: 1.1rem; }
.topic p { margin: 0 0 0.5rem; }
dl.entries { display: grid; grid-template-columns: minmax(150px, max-content) 1fr; gap: 0.55rem 1.4rem; margin: 0; }
dl.entries dt { font-family: var(--mono); font-weight: 700; color: var(--accent-strong); }
dl.entries.agents dt { color: var(--agent); }
dl.entries.source dt { color: var(--amber); }
dl.entries dd { margin: 0; color: var(--text-dim); }
.achievements { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 0.6rem; }
.achievement {
  display: flex; gap: 0.8rem; align-items: center; padding: 0.6rem 0.8rem;
  background: var(--bg-card); border: 1px solid var(--border-soft); border-radius: 4px;
}
.achievement img { width: 48px; height: 48px; image-rendering: pixelated; border-radius: 3px; flex: none; }
.achievement strong { display: block; font-family: var(--mono); font-size: 0.92rem; color: var(--text); }
.achievement span { color: var(--text-dim); font-size: 0.88rem; }
.boards { margin: 0; padding-left: 1.2rem; }
.sources { color: var(--text-faint); font-size: 0.85rem; margin-top: 2.4rem; }

[dir="rtl"] .doc .intro { border-left: none; border-right: 3px solid var(--accent); border-radius: 6px 0 0 6px; }
[dir="rtl"] .topbar nav { margin-left: 0; margin-right: auto; }

@media (max-width: 640px) {
  .topbar nav { display: none; }
  dl.entries { grid-template-columns: 1fr; gap: 0.1rem; }
  dl.entries dd { margin-bottom: 0.7rem; }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  .shot img { transition: none; }
}
"""
