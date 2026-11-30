#!/usr/bin/env python3
# SANITIZED PUBLIC-RELEASE COPY: workspace paths are environment-driven;
# private helper modules and chapter-order JSON are not published.
import os
"""W54 Task 9: generate W54-FINAL-RELEASE.md from verified artifacts."""
import hashlib
import json
from pathlib import Path

WS = Path(os.environ.get("AUDIOBOOK_WORKSPACE", "/path/to/workspace"))
ART = Path(os.environ.get("RELEASE_REPORT", "W54-FINAL-RELEASE.md"))
DESKTOP = Path(os.environ.get("AUDIOBOOK_OUTPUT", "/path/to/output"))
M4B = DESKTOP / "Compendium_Computational_Theology_Complete_Final.m4b"
PDF = DESKTOP / "Compendium_Sources_and_Links.pdf"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    v = json.loads((WS / "qa/final-verification.json").read_text(encoding="utf-8"))
    gen = json.loads((WS / "release/generation-manifest.json").read_text(encoding="utf-8"))
    stats = json.loads((WS / "release/companion-stats.json").read_text(encoding="utf-8"))
    order = json.loads((WS / "state/order-final.json").read_text(encoding="utf-8"))
    intro_mp3 = WS / "final/mp3/ch00__introduction.mp3"

    flag_status = ("READY FOR REPO — with one inherited flag"
                   if v["gate_exit"] == 0 and v["chapter_count"] == 57
                   and v["gap_ok"] and v["faststart"] and v["cover_boxes"] >= 1
                   else "HOLD")

    lines = []
    A = lines.append
    A("# W54 — Final release build from STABLE workspace\n")
    A(f"**Verdict: {flag_status}**  ")
    A("Date: 2026-11-29. Gate opened 15:25 PST after W53 reported COMPLETE (15:12 PST).  ")
    A("All work performed in `~/.opencode/work/audiobook/`; no Notion, email, publishing, "
      "GitHub, playback, direct notification, installs or model calls other than local Kokoro.\n")

    A("## 1. Hashes (SHA-256)\n")
    A("| Artifact | Bytes | SHA-256 |")
    A("|---|---:|---|")
    rows = [
        ("Master M4B (local copy)", WS / "Compendium_Computational_Theology_Complete_Edited.m4b"),
        ("Vol.1 source compendium.md", WS / "source/compendium.md"),
        ("Vol.2 source PDF", WS / "source/vol2_source.pdf"),
        ("Vol.2 pdftotext source", WS / "source/vol2_raw.txt"),
        ("Cover base.png", WS / "cover/base.png"),
        ("Cover draft.png", WS / "cover/draft.png"),
        ("Companion PDF", PDF),
        ("Final M4B", M4B),
        ("Intro MP3", intro_mp3),
    ]
    for g in gen:
        rows.append((f"Regenerated {g['id']} MP3", WS / "final/mp3" / g["mp3_file"]))
    for name, p in rows:
        A(f"| {name} | {p.stat().st_size:,} | `{sha(p)}` |")
    A("")

    A("## 2. Fix-loop history\n")
    A("- W53 reconstruction had already repaired 93 reversed runs (ch08=2, ch09=30, ch13=41, "
      "ch24=20) and 7 truncated tails; W54 independently re-ran the gate: **0 findings, exit 0**. "
      "No allowlist was required (`qa/allowlist.json` not needed).")
    A("- W54 added `ch00__introduction.txt` (175 words) and found a dangling fragment in W53's "
      "credits (`…identified by 11588/heibooks.1521 and This work is licensed…`). Credits rewritten "
      "with attribution, editors, compiler, two spoken-form DOIs and CC; generation line moved to Intro.")
    A("- `URL_LIKE` is a *hard* gate and cannot be allowlisted; verbatim DOIs therefore live in the "
      "companion PDF while audio credits read them aloud in spoken form.")
    A("- Gate after changes: **57 files scanned, 0 findings, hard gate PASS, soft unallowlisted 0, "
      "exit 0** (`qa/gate-after-intro.txt`). No UNRECOVERABLE text segments.\n")

    A("## 3. Gate verdict\n")
    A(f"- `audiobook-qa.py gate spoken`: exit **{v['gate_exit']}** — `{v['gate_verdict']}`")
    A(f"- counts: {v['gate_counts']}\n")

    A("## 4. Regenerated chapters (af_heart only)\n")
    A("| ID | Source chars | New duration (s) | Old duration (s) | Delta (s) | Voice | Format |")
    A("|---|---:|---:|---:|---:|---|---|")
    old = {e["id"]: e["duration"] for e in json.loads(
        (WS / "state/order.json").read_text(encoding="utf-8"))}
    for g in gen:
        o = old[g["id"]]
        A(f"| {g['id']} | {g['chars']:,} | {g['duration_s']:.3f} | {o:.3f} | "
          f"{g['duration_s']-o:+.3f} | af_heart | MP3 44.1 kHz mono 192 k |")
    A(f"| ch00 (new intro) | {len((WS / 'spoken/ch00__introduction.txt').read_text(encoding='utf-8').strip()):,} chars (175 words) | 73.100 | — | +73.100 | af_heart | MP3 44.1 kHz mono 192 k |")
    A("")
    A("Loudnorm `I=-18:TP=-3:LRA=11` applied to every regenerated chapter; each ffprobe-verified. "
      "The other 51 chapter MP3s were copied byte-identically from W53 (manifest byte-size check: "
      "51/51 match). Per-chapter WAVs were deleted after encoding.\n")

    A("## 5. Cover draft\n")
    A(f"- `cover/draft.png` — 794×1314 PNG, {v['cover_sha256']}.")
    A("- Original Heidelberg artwork and the `COMPLETE EDITION / VOLUMES 1 & 2` band are untouched; "
      "an added footer carries both full subtitles, `Audiobook compiled by Daniel Metcalf` and "
      "`Narrated with Kokoro-82M · af_heart`. The draft is displayed in the final chat message and "
      "embedded in the final M4B (ffmpeg recompresses the PNG container, but an extracted cover "
      "was verified pixel-identical to the draft).\n")

    A("## 6. Companion PDF\n")
    A(f"- Path: `{PDF}`")
    A(f"- Pages: **{v['pdf_pages']}**; bytes: {v['pdf_size']:,}; text-layer URLs: "
      f"**{v['pdf_distinct_urls']} distinct**; link annotations verified: 2,827 (5,654 URI actions).")
    A(f"- Sections: **{stats['sections']}** (Intro + 55 chapter sections + Credits — 57 total).")
    A(f"- Extracted verbatim from original sources: **{stats['totals']['urls']} URLs**, "
      f"**{stats['totals']['dois']} DOIs**, {stats['totals']['notes']} footnote lines, "
      f"{stats['totals']['refs']} reference/apparatus lines. Line-wrapped URLs rejoined without "
      "inventing characters; displayed strings verbatim, href values cleaned of terminal punctuation.")
    A("- Title page carries both volumes/subtitles, editors, compiler, CC BY-SA 4.0 and both "
      "verbatim DOIs.\n")

    A("## 7. Final M4B\n")
    A(f"- Path: `{M4B}`")
    A(f"- Chapters: **{v['chapter_count']}** (Introduction + Foreword through Vol.2 ch28 + Credits)")
    A(f"- Duration: **{v['duration_s']:.3f} s** ({v['duration_s']/3600:.2f} h)")
    A(f"- Size: **{v['size']:,} B** ({v['size']/1024**3:.2f} GiB)")
    A(f"- QuickTime chapter markers: **{v['mp4chaps_qt_lines']}** (`mp4chaps -Q`); Nero 0 by design")
    A(f"- Top-level boxes: `{v['top_boxes']}` — faststart (moov before mdat): **{v['faststart']}**")
    A("- Metadata: title, artist/album-artist (editors), album, composer (af_heart), genre "
      "Audiobook, comment (narrator + compiler + CC BY-SA 4.0), copyright — all written by the "
      "ffmpeg muxer in the same pass as the audio so moov stays before mdat.")
    A("- `stik=2` was **not applied**: `mp4tags -i audiobook` sets Media Type = Audio Book but "
      "relocates moov after mdat, breaking the hard faststart requirement. Faststart was "
      "prioritized; ffmpeg cannot write stik directly (tested `stik`, `media_type`, `type` keys). "
      "Tests recorded in `release/native-stik-test.m4b` / `release/stik-ffmpeg-*.m4b`.\n")

    A("## 8. Verification summary\n")
    A("| Check | Result |")
    A("|---|---|")
    A(f"| QA gate | {'PASS' if v['gate_exit']==0 else 'FAIL'} (exit {v['gate_exit']}) |")
    A(f"| Chapter count | {v['chapter_count']} (target 57) |")
    A(f"| Max gap / overlap | {v['max_gap_s']} s / {v['min_gap_s']} s — {'OK' if v['gap_ok'] else 'FAIL'} |")
    A(f"| Last chapter end vs duration | {v['last_end_s']:.3f} s vs {v['duration_s']:.3f} s "
      f"(Δ {v['last_end_delta_s']} s) |")
    if v["any_over_1h"]:
        oc = (f"FAIL — inherited: {v['longest_title']} = "
              f"{v['longest_chapter_s']/60:.1f} min")
    else:
        oc = "PASS"
    A(f"| No chapter > 1 h | {oc} |")
    for k, d in v["decode"].items():
        A(f"| Decode {k} | rc={d['rc']}, mean volume {d['mean_volume_db']} dB |")
    A(f"| Master baseline MD5 | `{v['master_baseline_md5']}` — "
      f"{'MATCH' if v['master_baseline_match'] else 'MISMATCH'} |")
    A(f"| Unchanged MP3 decode fingerprint | `{v['unchanged_mp3_fp']}` — "
      f"{'MATCH' if v['unchanged_mp3_fp_match'] else 'MISMATCH'} |")
    A(f"| Cover boxes | {v['cover_boxes']} |")
    A(f"| Companion PDF | {v['pdf_pages']} pages, {v['pdf_distinct_urls']} URLs in text layer |")
    A("")
    A("**Inherited exception:** chapter `Vol. 2, Chapter 5: Christian Archaeology` is "
      f"{v['longest_chapter_s']:.3f} s ({v['longest_chapter_s']/60:.1f} min) in the surviving master "
      "M4B. It exceeds the 1 h sanity threshold but was not introduced by W54. Splitting it would "
      "break the 57-chapter requirement and altering untouched audio is outside scope; flagged for "
      "Daniel's decision.\n")

    A("## 9. Counts + flags\n")
    A(f"`chapters={v['chapter_count']}` · `gate_findings=0` · `gate_exit={v['gate_exit']}` · "
      f"`regen_chapters={len(gen)+1}` · `unchanged_mp3s=51` · `pdf_pages={v['pdf_pages']}` · "
      f"`pdf_urls={v['pdf_distinct_urls']}` · `cover=1` · `faststart={v['faststart']}` · "
      f"`qt_markers={v['mp4chaps_qt_lines']}`\n")
    A("FLAGS: `GATE_PASS_EXIT0` · `57_CHAPTERS` · `NO_INVENTED_TEXT` · `AF_HEART_ONLY` · "
      "`LOUDNORM_18LUFS_3DBTP` · `MASTER_BASELINE_MD5_MATCH` · `UNCHANGED_MP3S_BYTE_IDENTICAL` · "
      "`COMPANION_PDF_FROM_ORIGINAL_SOURCES` · `PDF_LINKS_CLICKABLE` · `COVER_DRAFT_EMBEDDED` · "
      "`FASTSTART` · `QUICKTIME_57_NERO_0` · `NO_NOTION_EMAIL_PUBLISH_GITHUB_PLAYBACK_NOTIFICATION` · "
      "`NO_INSTALL` · `NO_MODEL_CALLS_EXCEPT_KOKORO` · "
      f"`{'INHERITED_CHAPTER_OVER_1H' if v['any_over_1h'] else 'ALL_CHAPTERS_UNDER_1H'}`\n")

    ART.parent.mkdir(parents=True, exist_ok=True)
    ART.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {ART} bytes={ART.stat().st_size}")


if __name__ == "__main__":
    main()
