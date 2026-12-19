# Compendium of Computational Theology

A complete 57-chapter audiobook (~29.6 hours) of both volumes of the *Compendium of Computational Theology*, narrated locally with Kokoro-82M (voice `af_heart`, no cloud text-to-speech), together with a companion PDF that preserves every URL, DOI and reference note removed from the narrated text, and the verbatim source PDFs.

Compiled by **Daniel Metcalf**. Narration is an abridgement of apparatus only: URLs, DOIs, footnotes and reference lists are removed from speech and reproduced verbatim in the companion PDF. No narration text was invented.

## Source works

Edited by **Christopher A. Nunn** and **Frederike van Oorschot**, published by **heiBOOKS** (Heidelberg University Publishing).

| Volume | Title | DOI | Catalog |
|---|---|---|---|
| Vol. 1 | *Introducing Digital Humanities to Theology* | [10.11588/heibooks.1521](https://doi.org/10.11588/heibooks.1521) | <https://books.ub.uni-heidelberg.de/heibooks/catalog/book/1521> |
| Vol. 2 | *Introducing Theology to Digital Humanities* | [10.11588/heibooks.1748](https://doi.org/10.11588/heibooks.1748) | <https://books.ub.uni-heidelberg.de/heibooks/catalog/book/1748> |

## Rights

The source volumes are published under **CC BY-SA 4.0** (Creative Commons Attribution-ShareAlike 4.0 International). This compilation - the audiobook, the companion PDF and the production scripts - is released under the same license. The full legal code is in [LICENSE](LICENSE). Attribution to the volume editors and publisher is retained in the audiobook front matter and credits, in the companion PDF title page, and in the repository README.

## Files

| File | Bytes | Notes |
|---|---:|---|
| [vol-1.pdf](vol-1.pdf) | 14,311,348 | Source PDF, Volume 1 (verbatim, never edited) |
| [vol-2.pdf](vol-2.pdf) | 11,928,114 | Source PDF, Volume 2 (verbatim, never edited) |
| [audiobook.m4b](audiobook.m4b) | 1,624,203,463 | Final 57-chapter audiobook (M4B/AAC, ~29.6 h, dual-style native chapter markers). Stored with **Git LFS**: the repository holds a 135-byte pointer; the size and SHA-256 above describe the LFS object (`b45d1ec4dfc4846d8a374b3fe433c9ca733e89999c6d10e174e8c67af3e49b83`) |
| [companion.pdf](companion.pdf) | 1,232,859 | *Compendium_Sources_and_Links.pdf*: all URLs, DOIs and apparatus removed from narration, grouped by chapter (334 pages) |
| [production/](production/) | - | Build scripts, QA tooling notes and the provenance record ([METHOD.md](production/METHOD.md)) |

## Listening

1. Add `audiobook.m4b` to Apple Books (**File > Open**, or drag it onto the window). Keep the `.m4b` extension and store the file locally; chapter data is read from the file itself.
2. The table of contents shows all 57 native chapter markers (Introduction, Foreword, the volume chapters, Credits).
3. If chapters do not appear, remove the file from the library and re-add the local copy rather than streaming it.

## Production notes

The build pipeline, tools, verification results and the list of intentionally unpublished workspace-private inputs are documented in [production/METHOD.md](production/METHOD.md). The scripts are sanitized public-release copies with workspace paths driven by environment variables.