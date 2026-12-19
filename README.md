# Commons-Based Peer Production Audiobooks

A small themed collection on commons-based peer production of knowledge goods: a complete 57-chapter audiobook of the *Compendium of Computational Theology* (Vols. 1-2, CC BY-SA 4.0) and the verbatim MIT Press PDF of *Peer Production* (CC BY-NC-ND 4.0). Each work keeps its own license.

## Contents

- [Background](#background)
- [Structure](#structure)
- [Works](#works)
- [File inventory](#file-inventory)
- [Contributing](#contributing)
- [License](#license)

## Background

Both works examine how knowledge goods are produced and shared outside conventional publishing markets. The *Compendium of Computational Theology* (heiBOOKS, Heidelberg University Publishing) is a two-volume introduction to computational methods in theology, here narrated in full as an audiobook with a companion PDF preserving all apparatus. *Peer Production* (The MIT Press, Essential Knowledge series) is a short book on collaborative production, included verbatim under its Creative Commons noncommercial license.

The audiobook was narrated locally with Kokoro-82M (voice `af_heart`); no cloud text-to-speech service was used.

## Structure

```
compendium/                  # Compendium audiobook, companion PDF and source volumes - CC BY-SA 4.0
├── README.md
├── LICENSE                  # full CC BY-SA 4.0 legal code
├── audiobook.m4b            # Git LFS pointer to the 57-chapter audiobook
├── companion.pdf            # Compendium_Sources_and_Links.pdf
├── vol-1.pdf                # source PDF, volume 1
├── vol-2.pdf                # source PDF, volume 2
└── production/              # compendium-specific build scripts + METHOD.md
peer-production/             # Peer Production (MIT Press) - CC BY-NC-ND 4.0
├── README.md
├── NOTICE.md                # attribution, license links, no-AI-training notice
└── Peer_Production_MIT_Press_9780262055307.pdf
shared/                      # license-agnostic tooling
└── audiobook-qa.py          # narration text-QA linter and release gate
LICENSE                      # pointer: per-work licenses
README.md
```

## Works

| Work | Author | License | Source | Local files |
|---|---|---|---|---|
| *Compendium of Computational Theology*, Vol. 1: Introducing Digital Humanities to Theology | Nunn, van Oorschot (eds.) | CC BY-SA 4.0 | [doi:10.11588/heibooks.1521](https://doi.org/10.11588/heibooks.1521) · [catalog](https://books.ub.uni-heidelberg.de/heibooks/catalog/book/1521) | [compendium/vol-1.pdf](compendium/vol-1.pdf) |
| *Compendium of Computational Theology*, Vol. 2: Introducing Theology to Digital Humanities | Nunn, van Oorschot (eds.) | CC BY-SA 4.0 | [doi:10.11588/heibooks.1748](https://doi.org/10.11588/heibooks.1748) · [catalog](https://books.ub.uni-heidelberg.de/heibooks/catalog/book/1748) | [compendium/vol-2.pdf](compendium/vol-2.pdf) |
| Audiobook + companion (this compilation) | Daniel Metcalf (compiler) | CC BY-SA 4.0 | this repository | [compendium/audiobook.m4b](compendium/audiobook.m4b) · [compendium/companion.pdf](compendium/companion.pdf) |
| *Peer Production* | Hill, Pentzold, Shaw | CC BY-NC-ND 4.0 | [MIT Press PDF](https://direct.mit.edu/books/book-pdf/2629920/book_9780262055307.pdf) · [NOTICE](peer-production/NOTICE.md) | [peer-production/Peer_Production_MIT_Press_9780262055307.pdf](peer-production/Peer_Production_MIT_Press_9780262055307.pdf) |

More on each work: [compendium/README.md](compendium/README.md) · [peer-production/README.md](peer-production/README.md).

## Library

Thirteen verbatim, openly licensed peer-production and digital-humanities books are collected in [library/](library/), each unchanged under its own Creative Commons license. See [library/README.md](library/README.md) for the full table with sources and [library/LICENSE-NOTES.md](library/LICENSE-NOTES.md) for reuse terms.

- *Producing Open Source Software* (CC BY-SA 4.0)
- *Democracy, Markets and the Commons* (CC BY-SA 4.0)
- *Commons Museums* (CC BY-SA 4.0)
- *Computing Cultures* (CC BY-SA 4.0)
- *Cultural Heritage Data and Power* (CC BY-SA 4.0)
- *Infrastructures of Sense-Making* (CC BY-SA 4.0)
- *Open: The Philosophy and Practices that are Revolutionizing Education and Science* (CC BY 4.0)
- *Die Welt der Commons* (CC BY-SA 3.0)
- *Peer to Peer: The Commons Manifesto* (CC BY-NC-ND 4.0)
- *The Commons: Economic Alternatives in the Digital Age* (CC BY-NC-ND 4.0)
- *The Wealth of Networks* (CC BY-NC-SA 3.0)
- *Open Access* (CC BY 4.0)
- *Open Access and the Humanities* (CC BY-SA 4.0)

## File inventory

SHA-256 values were recomputed after the repository restructure. `audiobook.m4b` is stored with Git LFS, so its row describes the LFS object; the pointer file itself is 135 bytes.

| File | Bytes | SHA-256 |
|---|---:|---|
| `compendium/audiobook.m4b` (LFS object) | 1,624,203,463 | `b45d1ec4dfc4846d8a374b3fe433c9ca733e89999c6d10e174e8c67af3e49b83` |
| `compendium/companion.pdf` | 1,232,859 | `79a872077d566b834d266a277f48c650bf085dbbb1e57484ddf1a8a9d4a677e2` |
| `compendium/vol-1.pdf` | 14,311,348 | `10724b7de2668f814d67d390478eb8da9fb554e1e3b92a3d387fa58845fcf0db` |
| `compendium/vol-2.pdf` | 11,928,114 | `5f7223bf6c712dcac8409f334d8ccfd739988134e544b4c320564e488e6ad798` |
| `compendium/LICENSE` | 20,138 | `28a9529c7d0bb4dc51f4bf5c116a3d16ef247a052f7591466768ddf563fd1cf5` |
| `compendium/production/METHOD.md` | 4,102 | `2475bc6b08612fed17a7d9eb451a99ee90926705bafdf045b979ffcf750bd082` |
| `shared/audiobook-qa.py` | 12,715 | `bcdb6aaa871cf7e96abc53851949139e154f68a5ca40c6308b9e770ad15d5fd2` |
| `compendium/production/build_cover.py` | 1,897 | `346467a0c807f3a27466d049d0587508d20f019144a69679aa0d89846f74e389` |
| `compendium/production/build_companion.py` | 9,343 | `efa31bfe1ef973748caef7667b5458115b949e65fe58af985bca92bb1e8b5e91` |
| `compendium/production/generate_changed.py` | 3,976 | `da671055f816b215602004403a5aa349e5074df3821c94e84e3c79d85a6aa351` |
| `compendium/production/assemble_final.py` | 4,911 | `aec78057392c12bbd0e57bb7d75c16e71d426044d8944145a0659945612d8d5d` |
| `compendium/production/verify_final.py` | 6,168 | `998cb10823e114295fe97c22ded3d64a054e3e93f5473ae9a9000db5921eaf5b` |
| `compendium/production/build_report.py` | 9,673 | `575f8a883bc97bda4c113ee3d80741a4bb33af42028319f5cda882cb3f9715c5` |
| `peer-production/Peer_Production_MIT_Press_9780262055307.pdf` | 6,367,972 | `e5d562dd62496a4371c6f7b72da900a6fc71e49f82e1e63eeee320db9f8e5071` |
| `peer-production/NOTICE.md` | 1,323 | `cdc08a17065e557d69c9a1108fd9922a7a5f6992c6efb10ad49b92f616fdb857` |
| `LICENSE` (pointer) | 1,160 | `217c955f4304f11c6faf8c25a910e46f52c55713caf360eac014ccad8d70771d` |

## Contributing

Corrections and improvements are welcome as issues or pull requests. Please keep the rights rules intact: only rights-cleared material may be added, the *Peer Production* PDF must stay verbatim under CC BY-NC-ND 4.0, and nothing here may be relicensed or redistributed under other terms. Do not add material whose rights are unknown.

## License

Each work keeps its own license; see [LICENSE](LICENSE) for the per-work pointer.

- **compendium/** - CC BY-SA 4.0: [compendium/LICENSE](compendium/LICENSE)
- **peer-production/** - CC BY-NC-ND 4.0: [peer-production/NOTICE.md](peer-production/NOTICE.md)
- **shared/ tooling and documentation** - CC BY-SA 4.0 as part of this compilation