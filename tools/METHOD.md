# Method — Compendium of Computational Theology audiobook

## 1. Sources

- Volume 1: the publisher's compressed PDF of *Introducing Digital Humanities to
  Theology*, converted to plain Markdown text.
- Volume 2: the publisher's PDF of *Introducing Theology to Digital Humanities*,
  extracted with `pdftotext -layout`. Catalog page:
  https://books.ub.uni-heidelberg.de/heibooks/catalog/book/1748
- Source PDFs are included verbatim under `source/`; they were copied, never edited.

## 2. Text preparation

- Chapters were segmented using the tables of contents of the two volumes
  (55 chapter sections plus Foreword, Introduction and Credits = 57 sections).
- Narration text was cleaned deterministically: URLs, DOIs, ORCIDs, footnote
  markers, reference blocks and bylines were removed; rotated-PDF single-letter
  runs and truncated or dangling tails were repaired. No text was invented.
- `tools/audiobook-qa.py` is the release gate. Checks: `REVERSED_TEXT`, `URL_LIKE`,
  `FOOTNOTE_FRAG`, `BYLINE_ORPHAN`, `DANGLING_TEXT`, `TRUNCATION`. `REVERSED_TEXT`
  and `URL_LIKE` are hard gates. Final result: **57 files scanned, 0 findings,
  exit 0**. Verbatim DOIs therefore appear in this document and in the companion
  PDF, while the spoken credits use a spoken form of the identifiers.

## 3. Narration

- Local Kokoro-82M text-to-speech, voice `af_heart`, speed 1.0. No cloud TTS,
  no model installation and no model changes.
- Regenerated chapters: Introduction (new), Vol.1 chapters 8, 9, 13 and 24, and
  Credits. Loudness-normalized to `I=-18 LUFS, TP=-3 dBTP, LRA=11`.
- All 51 other chapter MP3s were carried over byte-identically from the recovered
  master (byte-size check 51/51 match).
- Encoded as 44.1 kHz mono MP3 at 192 kbps; per-chapter WAV intermediates deleted.

## 4. Assembly

- 57 MP3s concatenated and encoded to AAC 128 kbps in a single FFmpeg pass with
  `+faststart` (moov atom before mdat).
- 57 QuickTime chapter markers added with `mp4chaps`; Nero markers intentionally
  left at 0.
- Cover added with `mp4art`; title, artist, album-artist, album, composer, genre,
  comment and copyright tags written with `mp4tags` in a separate pass.
- `stik=2` was deliberately not applied: the available `mp4tags` build relocates
  the moov atom after mdat when setting the audiobook media type, which would
  break the faststart requirement. Faststart was prioritized.

## 5. Companion PDF

- Built **only from the original sources**, never from cleaned narration text.
- Line-wrapped URLs and DOIs were rejoined without inventing characters; display
  strings are verbatim and href values are cleaned of terminal punctuation.
- Rendered to a 334-page PDF with clickable link annotations (2,827 annotations /
  5,654 URI actions) and 2,081 distinct URLs in the text layer.
- Title page carries both volume titles and subtitles, editors, compiler,
  CC BY-SA 4.0 and both verbatim DOIs.

## 6. Verification

- QA gate: exit 0, 57 files, zero findings.
- `ffprobe`: 57 chapters, 106,571.577 s, 1,624,203,278 B, AAC 44.1 kHz mono.
- `mp4chaps -Q`: 57 QuickTime markers, Nero 0.
- Top-level atoms: ftyp, moov, free, mdat — faststart true.
- Decode checks at start, middle and end: rc=0; mean volume about -18 dB.
- Master decode fingerprint `07881307eb6e11178901df900ab3fd4a` and unchanged-MP3
  fingerprint `268b2314f7b395e109b59134382f3e5f`: both match baseline.
- Cover: one embedded image, pixel-identical to the approved draft after
  extraction.
- PDF: 334 pages, 2,081 distinct URLs in text layer, links clickable.
- Inherited exception retained: Vol.2 ch5 “Christian Archaeology” is 62.2 min.

## 7. Not published

The clean spoken-text directory, the chapter-order JSON, the private segmentation
helper imported by `build_companion.py`, intermediate WAV/MP3 files, local build
logs and workspace-specific configuration are intentionally excluded. The scripts
in `tools/` are sanitized copies: their workspace paths come from environment
variables (`AUDIOBOOK_WORKSPACE`, `AUDIOBOOK_OUTPUT`, `AUDIOBOOK_QA_SCRIPT`,
`KOKORO_TTS_BIN`, `RELEASE_REPORT`) and they are provided for provenance rather
than turnkey re-execution.
