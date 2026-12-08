"""Markdown -> HTML for the website's privacy and delete-data pages.

Used by tools/build_docs.py. Only the Markdown those documents use is
understood: # and ## headings, paragraphs, "- " and "1. " lists, "> "
quotes, "---" lines, and inline **bold**, `code` and [links](url).

convert() returns (title, updated, body_html); each ## heading starts a
<section class="card">.
"""
import html
import re


def inline(text):
    """Escapes HTML, then turns **bold**, `code` and [text](url) into tags."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)",
                  lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>',
                  text)
    return text


def convert(markdown, plain=False):
    """Returns (title, updated, body_html). Each ## heading starts a
    <section> card.

    With plain=True the markup has no cards, quotes or classes at all, only
    headings, paragraphs, lists, bold and links: the parts a Google Sites
    text box keeps when pasted into, so Sites applies its own theme."""
    title = "Privacy Policy"
    updated = ""
    out = []
    in_section = False
    list_tag = None  # "ul" or "ol" while inside a list
    paragraph = []

    def close_paragraph():
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()

    def close_list():
        nonlocal list_tag
        if list_tag:
            out.append(f"</{list_tag}>")
            list_tag = None

    def open_list(tag):
        nonlocal list_tag
        if list_tag != tag:
            close_list()
            out.append(f"<{tag}>")
            list_tag = tag

    for raw in markdown.splitlines():
        line = raw.strip()

        if not line:
            close_paragraph()
            close_list()
        elif line.startswith("# "):
            close_paragraph()
            close_list()
            title = line[2:].strip()
        elif line.startswith("## "):
            close_paragraph()
            close_list()
            if not plain:
                if in_section:
                    out.append("</section>")
                out.append('<section class="card">')
                in_section = True
            out.append(f"<h2>{inline(line[3:].strip())}</h2>")
        elif line.startswith("> "):
            close_paragraph()
            close_list()
            if plain:
                out.append(f"<p>{inline(line[2:])}</p>")
            else:
                out.append(f'<blockquote class="summary">{inline(line[2:])}</blockquote>')
        elif line == "---":
            close_paragraph()
            close_list()
        elif line.startswith("- "):
            close_paragraph()
            is_check = line[2:].startswith("✅")
            if plain and is_check:
                # No CSS to hide the bullet, so a ✅ line is its own paragraph.
                close_list()
                out.append(f"<p>{inline(line[2:])}</p>")
            else:
                open_list("ul")
                # Items that start with their own ✅ don't also need a dot.
                css = ' class="check"' if is_check else ""
                out.append(f"<li{css}>{inline(line[2:])}</li>")
        elif re.match(r"^\d+\.\s", line):
            close_paragraph()
            open_list("ol")
            out.append(f"<li>{inline(re.sub(r'^\d+\.\s', '', line))}</li>")
        elif line.startswith("**Last updated"):
            # Shown in the page header, under the title.
            close_paragraph()
            updated = line.strip("*").strip()
        else:
            close_list()
            paragraph.append(line)

    close_paragraph()
    close_list()
    if in_section:
        out.append("</section>")
    return title, updated, "\n".join(out)
