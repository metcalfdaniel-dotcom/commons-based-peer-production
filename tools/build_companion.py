#!/usr/bin/env python3
# SANITIZED PUBLIC-RELEASE COPY: workspace paths are environment-driven;
# private helper modules and chapter-order JSON are not published.
"""W54 Task 6: build companion Sources-and-Links PDF from ORIGINAL sources.

Never reads cleaned spoken text. Reuses W53's TOC-anchored segmentation on
source/compendium.md (Vol.1) and source/vol2_raw.txt (Vol.2 pdftotext) to group
every stripped URL, DOI and reference block under its own chapter section.
"""
import html
import json
import re
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(W / "state"))
import build_spoken as bs  # noqa: E402

OUT_HTML = W / "release/companion.html"
STATS = W / "release/companion-stats.json"

URL_RE = re.compile(r"https?://[^\s<>\"')\]]+|www\.[^\s<>\"')\]]+", re.I)
DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s<>\"')\],;]+")
NOTE_HEADERS = bs.NOTE_HEADERS

DOI1 = "10.11588/heibooks.1521"
DOI2 = "10.11588/heibooks.1748"
LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"


def note_cut(segments):
    for i, s in enumerate(segments):
        t = re.sub(r"\s+\d{1,4}$", "", s.strip())
        if NOTE_HEADERS.match(t) and len(t.split()) <= 4:
            return i
    return len(segments)


def extra_lines(body):
    """Verbatim material the narration cleaner discarded."""
    cut = note_cut(body)
    refs = [s.strip() for s in body[cut:] if s.strip()]
    notes = []
    in_note = False
    for s in body[:cut]:
        t = s.strip()
        if re.match(r"^\s*\d{1,2}\s+\S", s) and not re.match(r"^\s*\d{1,2}\.\s", s):
            notes.append(t)
            in_note = True
            continue
        if in_note:
            if not t:
                in_note = False
            elif s[:1].isspace() or re.match(r"^\[?\d{4}\]", s) or re.match(r"^[\[\(]", s):
                notes.append(t)
                continue
            else:
                in_note = False
    return notes, refs


def anchors_for():
    v1 = bs.load_segments(W / "source/compendium.md")
    v2 = bs.load_segments(W / "source/vol2_raw.txt")
    v1_start = next(i for i, l in enumerate(v1) if l.strip() == "Foreword"
                    and any("Since 2019" in x for x in v1[i+1:i+6]))
    v2_start = next(i for i, l in enumerate(v2)
                    if "List of Authors" in l and re.search(r"\d", l)) + 1
    anchors = {}
    for vol, lines, titles, start in [(1, v1, bs.V1_TITLES, v1_start),
                                       (2, v2, bs.V2_TITLES, v2_start)]:
        for idx, title in enumerate(titles, 1):
            pos, span = bs.find_anchor(lines, title, start)
            if pos is None:
                raise SystemExit(f"anchor not found: vol{vol} ch{idx}: {title}")
            anchors[(vol, idx)] = (pos, span, len(lines))
    return anchors, v1, v2


def esc(s):
    return html.escape(s, quote=False)


def join_wrapped(raw):
    """Rejoin URLs/DOIs broken by source line wrapping (no characters invented)."""
    lines = raw.split("\n")
    for i in range(len(lines) - 1):
        nxt = lines[i + 1]
        if not nxt or not (nxt[0].islower() or nxt[0].isdigit()):
            continue
        if re.search(r"((?:https?://|www\.|10\.\d{4,9}/)\S*[./])$", lines[i]):
            lines[i] = lines[i] + nxt
            lines[i + 1] = ""
    return "\n".join(lines)


def link_line(url):
    u = esc(url)
    target = url.rstrip(".,;")
    href = target if target.lower().startswith(("http://", "https://")) else "https://" + target
    return f'<a href="{esc(href)}">{u}</a>'


def doi_line(doi):
    return f'<a href="https://doi.org/{esc(doi.rstrip(".,;"))}">{esc(doi)}</a>'


def main():
    order = json.loads((W / "state/order.json").read_text(encoding="utf-8"))
    anchors, v1, v2 = anchors_for()
    sections = []
    stats = []

    def add(title, urls, dois, notes, refs, source):
        urls = sorted(set(urls))
        dois = sorted(set(dois))
        parts = [f'<section class="chapter"><h2>{esc(title)}</h2>',
                 f'<p class="src">Source: {esc(source)}</p>']
        if urls:
            parts.append("<h3>Links</h3><ul class='links'>")
            parts += [f"<li>{link_line(u)}</li>" for u in urls]
            parts.append("</ul>")
        if dois:
            parts.append("<h3>Digital object identifiers</h3><ul class='links'>")
            parts += [f"<li>{doi_line(d)}</li>" for d in dois]
            parts.append("</ul>")
        if notes:
            parts.append("<h3>Footnotes removed from narration</h3><ul class='refs'>")
            parts += [f"<li>{esc(n)}</li>" for n in notes]
            parts.append("</ul>")
        if refs:
            parts.append("<h3>References / apparatus removed from narration</h3>"
                         "<ul class='refs'>")
            parts += [f"<li>{esc(r)}</li>" for r in refs]
            parts.append("</ul>")
        if not (urls or dois or notes or refs):
            parts.append("<p class='none'>No stripped links or references in this section.</p>")
        parts.append("</section>")
        sections.append("\n".join(parts))
        stats.append({"section": title, "urls": len(urls), "dois": len(dois),
                      "notes": len(notes), "refs": len(refs)})

    # Intro section — the two volume DOIs and license are recorded verbatim.
    add("Introduction (new audiobook front matter)",
        [LICENSE_URL, f"https://doi.org/{DOI1}", f"https://doi.org/{DOI2}"],
        [DOI1, DOI2], [], [], "new front matter / volume imprint")

    for e in order:
        if e["volume"] == 0:
            continue
        vol, vch = e["volume"], e["volume_chapter"]
        lines = v1 if vol == 1 else v2
        pos, span, total = anchors[(vol, vch)]
        next_pos = min([p for (v, c), (p, s, t) in anchors.items()
                        if v == vol and c > vch], default=total)
        body = lines[pos + span:next_pos]
        raw = join_wrapped("\n".join(body))
        urls = URL_RE.findall(raw)
        dois = DOI_RE.findall(raw)
        notes, refs = extra_lines(body)
        src = "compendium.md (Volume 1 source)" if vol == 1 else "vol2_source.pdf (Volume 2 source, pdftotext -layout)"
        add(e["title"], urls, dois, notes, refs, src)

    # Credits section — verbatim DOIs + CC license.
    add("Credits (revised end matter)",
        [LICENSE_URL, f"https://doi.org/{DOI1}", f"https://doi.org/{DOI2}"],
        [DOI1, DOI2], [], [], "volume imprints / license")

    css = """
    @page { size: A4; margin: 18mm 16mm 16mm 16mm;
            @bottom-center { content: counter(page); font: 9pt Helvetica; color: #666; } }
    body { font: 10pt/1.35 Helvetica, Arial, sans-serif; color: #1a1a1a; }
    h1 { font-size: 26pt; line-height:1.1; margin:0 0 6mm 0; }
    h2 { font-size: 13pt; border-bottom:1px solid #cc6355; padding-bottom:2mm;
         margin:8mm 0 3mm 0; break-after:avoid; }
    h3 { font-size: 10pt; color:#8a3b2f; margin:4mm 0 1.5mm 0; break-after:avoid; }
    .title-page { page-break-after: always; padding-top: 22mm; }
    .kicker { font-size:10pt; letter-spacing:2px; color:#8a3b2f; margin-bottom:10mm; }
    .sub { font-size:14pt; font-weight:bold; margin:1mm 0; }
    .meta { margin-top:12mm; font-size:11pt; line-height:1.7; }
    ul { margin:0 0 3mm 0; padding-left:5mm; }
    li { margin:0 0 1mm 0; overflow-wrap:anywhere; }
    .links { list-style:none; padding-left:2mm; }
    .links li:before { content:'↗ '; color:#8a3b2f; }
    .refs li { color:#333; }
    .src { font-size:8pt; color:#777; margin:0 0 2mm 0; }
    .none { font-size:9pt; color:#888; }
    a { color:#1a4d8f; text-decoration:none; }
    section.chapter { page-break-inside:auto; }
    """

    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
    <title>Compendium of Computational Theology — Sources and Links</title>
    <style>{css}</style></head><body>
    <div class="title-page">
      <div class="kicker">COMPANION TO THE COMPLETE AUDIOBOOK</div>
      <h1>Compendium of<br>Computational Theology</h1>
      <p class="sub">Complete Edition — Volumes 1 &amp; 2</p>
      <p class="meta">
      Volume 1: <em>Introducing Digital Humanities to Theology</em><br>
      Volume 2: <em>Introducing Theology to Digital Humanities</em><br><br>
      Edited by Christopher A. Nunn and Frederike van Oorschot<br>
      Audiobook compiled by Daniel Metcalf<br><br>
      All URLs, digital object identifiers and reference apparatus removed from
      the narrated text, reproduced verbatim and grouped by chapter.<br><br>
      Licensed under Creative Commons Attribution-ShareAlike 4.0
      (<a href="{LICENSE_URL}">CC BY-SA 4.0</a>).<br>
      Volume 1: <a href="https://doi.org/{DOI1}">{DOI1}</a><br>
      Volume 2: <a href="https://doi.org/{DOI2}">{DOI2}</a>
      </p>
    </div>
    {''.join(sections)}
    </body></html>"""

    OUT_HTML.write_text(doc, encoding="utf-8")
    totals = {k: sum(s[k] for s in stats) for k in ("urls", "dois", "notes", "refs")}
    STATS.write_text(json.dumps({"sections": len(stats), "totals": totals,
                                 "per_section": stats}, indent=2), encoding="utf-8")
    print(f"sections={len(stats)} urls={totals['urls']} dois={totals['dois']} "
          f"notes={totals['notes']} refs={totals['refs']} html_bytes={OUT_HTML.stat().st_size}")


if __name__ == "__main__":
    main()
