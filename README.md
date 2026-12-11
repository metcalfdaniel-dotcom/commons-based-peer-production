# Commons-Based Peer Production Audiobooks

> **A themed collection on commons-based peer production of knowledge goods.** This repository brings together two works: the *Compendium of Computational Theology* (Vols. 1-2, complete 57-chapter audiobook, CC BY-SA 4.0; below), and *Peer Production* by Benjamin Mako Hill, Christian Pentzold & Aaron Shaw (MIT Press, verbatim PDF under CC BY-NC-ND 4.0). Each work keeps its own license; see "Licenses (per work)" at the end.

## Repository layout

```
compendium-of-computational-theology/   # Compendium of Computational Theology Vols. 1-2 audiobook + companion/build files — CC BY-SA 4.0 (root LICENSE)
compendium-of-computational-theology/audio/Compendium_Computational_Theology_Complete_Final.m4b
compendium-of-computational-theology/audio/Compendium_Sources_and_Links.pdf
compendium-of-computational-theology/source/Compendium_of_Computational_Theology_Vol2.pdf
compendium-of-computational-theology/source/compendium-of-computational-theology-vol-1-introducing-digital-humanities-to-theology-9783911056199_compress.pdf
compendium-of-computational-theology/tools/METHOD.md
compendium-of-computational-theology/tools/assemble_final.py
compendium-of-computational-theology/tools/audiobook-qa.py
compendium-of-computational-theology/tools/build_companion.py
compendium-of-computational-theology/tools/build_cover.py
compendium-of-computational-theology/tools/build_report.py
compendium-of-computational-theology/tools/generate_changed.py
compendium-of-computational-theology/tools/verify_final.py
peer-production/                        # Peer Production (MIT Press) — verbatim PDF only, CC BY-NC-ND 4.0 (see peer-production/NOTICE.md)
peer-production/NOTICE.md
peer-production/Peer_Production_MIT_Press_9780262055307.pdf
README.md
LICENSE                                 # CC BY-SA 4.0 — Compendium only; Peer Production is under CC BY-NC-ND 4.0 (see NOTICE.md)
```

A complete, 57-chapter audiobook (~29.6 hours) of both volumes of *Compendium of
Computational Theology*, together with a companion PDF that preserves every web link,
digital object identifier and reference note removed from the narrated text.

## Source works

- **Volume 1:** *Compendium of Computational Theology, Vol. 1: Introducing Digital
  Humanities to Theology*. Edited by Christopher A. Nunn and Frederike van Oorschot.
  DOI `10.11588/heibooks.1521`. Heidelberg University Publishing (heiBOOKS).
  Catalog page: https://books.ub.uni-heidelberg.de/heibooks/catalog/book/1521
- **Volume 2:** *Compendium of Computational Theology, Vol. 2: Introducing Theology
  to Digital Humanities*. Edited by Christopher A. Nunn and Frederike van Oorschot.
  DOI `10.11588/heibooks.1748`. Heidelberg University Publishing (heiBOOKS).
  Catalog page: https://books.ub.uni-heidelberg.de/heibooks/catalog/book/1748

The original volumes are published under **Creative Commons Attribution-ShareAlike
4.0 International (CC BY-SA 4.0)**.

## This compilation

Audiobook compiled by **Daniel Metcalf**. Narration was generated locally with
Kokoro-82M using the voice `af_heart`; no cloud text-to-speech service was used.
The narration is an abridgement of apparatus only: URLs, DOIs, footnotes and
reference lists were removed from speech and reproduced verbatim in the companion
PDF. No narration text was invented.

This compilation and the companion document are released under **CC BY-SA 4.0**.
See `LICENSE` for the complete legal code. Attribution to the volume editors and
publisher is retained in the audiobook's front matter and credits, in this README,
and in the companion PDF title page.

## File inventory

| File | Bytes | SHA-256 |
|---|---:|---|
| `compendium-of-computational-theology/audio/Compendium_Computational_Theology_Complete_Final.m4b` — Final 57-chapter audiobook (M4B / AAC, ~29.6 h; dual-style native chapter markers — QuickTime and Nero, 57 each; `stik=2` Audio Book; chapter display verified on macOS and iOS; stored with Git LFS, so the repository holds a pointer and the hash/size below describe the LFS object) | 1,624,203,463 | `b45d1ec4dfc4846d8a374b3fe433c9ca733e89999c6d10e174e8c67af3e49b83` |
| `compendium-of-computational-theology/audio/Compendium_Sources_and_Links.pdf` — Companion: all URLs, DOIs and apparatus removed from narration, grouped by chapter (334 pages) | 1,232,859 | `79a872077d566b834d266a277f48c650bf085dbbb1e57484ddf1a8a9d4a677e2` |
| `compendium-of-computational-theology/source/compendium-of-computational-theology-vol-1-introducing-digital-humanities-to-theology-9783911056199_compress.pdf` — Source PDF, Volume 1 | 14,311,348 | `10724b7de2668f814d67d390478eb8da9fb554e1e3b92a3d387fa58845fcf0db` |
| `compendium-of-computational-theology/source/Compendium_of_Computational_Theology_Vol2.pdf` — Source PDF, Volume 2 | 11,928,114 | `5f7223bf6c712dcac8409f334d8ccfd739988134e544b4c320564e488e6ad798` |
| `LICENSE` — Full Creative Commons Attribution-ShareAlike 4.0 International legal code | 20,138 | `28a9529c7d0bb4dc51f4bf5c116a3d16ef247a052f7591466768ddf563fd1cf5` |
| `compendium-of-computational-theology/tools/METHOD.md` — Build method, provenance and verification record | 4,075 | `88d7b4e67905e2b6814cd6ebeb449dd7a0bed7ebaa00f0e179ec7f1be4e867c9` |
| `compendium-of-computational-theology/tools/audiobook-qa.py` — Deterministic narration text-QA linter and release gate | 12,715 | `bcdb6aaa871cf7e96abc53851949139e154f68a5ca40c6308b9e770ad15d5fd2` |
| `compendium-of-computational-theology/tools/build_cover.py` — Cover footer generator | 1,897 | `346467a0c807f3a27466d049d0587508d20f019144a69679aa0d89846f74e389` |
| `compendium-of-computational-theology/tools/build_companion.py` — Companion PDF content builder (from original sources) | 9,343 | `efa31bfe1ef973748caef7667b5458115b949e65fe58af985bca92bb1e8b5e91` |
| `compendium-of-computational-theology/tools/generate_changed.py` — Regeneration of changed chapters with Kokoro-82M / af_heart | 3,976 | `da671055f816b215602004403a5aa349e5074df3821c94e84e3c79d85a6aa351` |
| `compendium-of-computational-theology/tools/assemble_final.py` — Final M4B assembly, chapters, cover and metadata | 4,911 | `aec78057392c12bbd0e57bb7d75c16e71d426044d8944145a0659945612d8d5d` |
| `compendium-of-computational-theology/tools/verify_final.py` — Final artifact verification | 6,168 | `998cb10823e114295fe97c22ded3d64a054e3e93f5473ae9a9000db5921eaf5b` |
| `compendium-of-computational-theology/tools/build_report.py` — Release report generator | 9,673 | `575f8a883bc97bda4c113ee3d80741a4bb33af42028319f5cda882cb3f9715c5` |

## Playing in Apple Books

1. Add `compendium-of-computational-theology/audio/Compendium_Computational_Theology_Complete_Final.m4b` to Apple Books
   (drag it onto the Books window, or use **File > Open**). Keep the `.m4b`
   extension and store the file locally; chapter data is read from the file itself.
2. Open the book. The **table of contents / chapters** control shows all **57**
   native QuickTime chapter markers: Introduction, Foreword, the volume chapters,
   and Credits. Use it to jump between chapters.
3. The rebuilt file carries **both** native QuickTime chapter markers and Nero
   chapters (**57 of each**), with `stik=2` (Audio Book). Chapter display was
   verified on macOS and iOS after the dual-chapter rebuild.
4. If chapters do not appear after adding the file, remove it from the library and
   re-add the local file (do not stream it from cloud storage), then reopen it.

## Provenance and reproducibility

See `compendium-of-computational-theology/tools/METHOD.md` for the full pipeline, tools, verification results and the
list of workspace-private inputs that are intentionally not published.
The scripts in `compendium-of-computational-theology/tools/` are sanitized copies with workspace paths driven by
environment variables.


## Peer Production (MIT Press)

- Benjamin Mako Hill, Christian Pentzold, and Aaron Shaw, *Peer Production*, The MIT Press (Essential Knowledge series), © 2026 Massachusetts Institute of Technology, ISBN 978-0-262-05480-5.
- Verbatim PDF (CC BY-NC-ND 4.0): [peer-production/Peer_Production_MIT_Press_9780262055307.pdf](peer-production/Peer_Production_MIT_Press_9780262055307.pdf) — see [peer-production/NOTICE.md](peer-production/NOTICE.md) for attribution, license links, and the publisher's no-AI-training notice.
- Source: https://direct.mit.edu/books/book-pdf/2629920/book_9780262055307.pdf

## Licenses (per work)

| Work | License |
|---|---|
| *Compendium of Computational Theology* vols. 1-2 and this compilation | CC BY-SA 4.0 (root `LICENSE`) |
| *Peer Production* PDF | CC BY-NC-ND 4.0 (see peer-production/NOTICE.md) — not relicensed under CC BY-SA |
