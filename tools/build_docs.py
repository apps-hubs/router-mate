#!/usr/bin/env python3
"""Builds privacy.html and terms.html from the Markdown sources.

    python3 tools/build_docs.py

Sources, in this website folder (content/):
  - PRIVACY.md -> privacy.html
  - TERMS.md -> terms.html
Run this after changing either file, then commit and push. The pages' web
addresses never change, so the Play Console privacy link stays valid.

The Markdown is turned into HTML by tools/markdown_to_html.py.
"""
import html
import importlib.util
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
PLAY_URL = "https://play.google.com/store/apps/details?id=com.arslanaslam.routermate"

PAGES = [
    # (Markdown source, output page, short browser-tab title)
    (SITE / "content" / "PRIVACY.md", "privacy.html", "Privacy Policy"),
    (SITE / "content" / "TERMS.md", "terms.html", "Terms of Use"),
]


def load_converter():
    """Imports convert() from tools/markdown_to_html.py."""
    path = SITE / "tools" / "markdown_to_html.py"
    spec = importlib.util.spec_from_file_location("markdown_to_html", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.convert


def slug(text):
    """'📺 Ads' -> 'ads', so section links like privacy.html#ads work."""
    text = re.sub(r"<[^>]+>", "", html.unescape(text))
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[\s_]+", "-", text)


def add_heading_ids(body):
    """Gives every <h2> an id, so links like privacy.html#ads work."""
    return re.sub(
        r"<h2>(.*?)</h2>",
        lambda m: f'<h2 id="{slug(m.group(1))}">{m.group(1)}</h2>',
        body,
    )


def page(tab_title, title, updated, body):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(tab_title)} – Router Mate</title>
  <meta name="description" content="{html.escape(tab_title)} for the Router Mate WiFi control app.">
  <meta name="theme-color" content="#0a0f1e">
  <link rel="icon" type="image/png" href="assets/favicon.png">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <nav class="container nav" aria-label="Main">
      <a class="brand" href="index.html">
        <img src="assets/icon-192.png" alt="" width="38" height="38">
        Router Mate
      </a>
      <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M4 7h16M4 12h16M4 17h16"/></svg>
      </button>
      <div class="nav-links" id="nav-links">
        <a href="index.html">Home</a>
        <a href="index.html#features">Features</a>
        <a href="index.html#faq">FAQ</a>
        <a href="privacy.html">Privacy</a>
        <a class="btn btn-primary" href="{PLAY_URL}" target="_blank" rel="noopener">Get the app</a>
      </div>
    </nav>
  </header>

  <main id="main">
    <div class="container doc-hero">
      <h1>{html.escape(title.split("—")[0].strip())}</h1>
      <p>{html.escape(updated)}</p>
    </div>
    <div class="container">
      <article class="doc">
{body}
      </article>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-grid">
      <div>
        <a class="brand" href="index.html"><img src="assets/icon-192.png" alt="" width="38" height="38">Router Mate</a>
        <p>© <span class="year">2026</span> Router Mate. All rights reserved.</p>
      </div>
      <nav class="footer-links" aria-label="Footer">
        <a href="index.html">Home</a>
        <a href="privacy.html">Privacy Policy</a>
        <a href="terms.html">Terms of Use</a>
        <a href="mailto:hi2youknow@gmail.com">Contact</a>
        <a href="{PLAY_URL}" target="_blank" rel="noopener">Google Play</a>
      </nav>
    </div>
  </footer>
  <script src="js/main.js" defer></script>
</body>
</html>
"""


def main():
    convert = load_converter()
    for source, output, tab_title in PAGES:
        markdown = source.read_text(encoding="utf-8")
        title, updated, body = convert(markdown)
        # A section-less intro (the "In short" line) still gets a card.
        if not body.lstrip().startswith(("<section", "<blockquote")):
            first = body.find("<section")
            intro, rest = (body, "") if first < 0 else (body[:first], body[first:])
            body = f'<section class="card">{intro}</section>{rest}'
        if body.count("<section") > body.count("</section>"):
            body += "</section>"
        (SITE / output).write_text(
            page(tab_title, title, updated, add_heading_ids(body)), encoding="utf-8"
        )
        print(f"Wrote {output}")


if __name__ == "__main__":
    main()
