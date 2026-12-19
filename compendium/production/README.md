# production/ - Compendium audiobook build scripts

Sanitized public-release copies of the scripts used to build and verify the *Compendium of Computational Theology* audiobook and its companion PDF. They are provided for provenance, not turnkey re-execution.

| Tool | Role | Compendium-specific |
|---|---|---|
| [assemble_final.py](assemble_final.py) | Final M4B assembly: concatenation, chapter markers, cover and metadata | Yes |
| [build_companion.py](build_companion.py) | Companion PDF content builder (from the original sources) | Yes |
| [build_cover.py](build_cover.py) | Cover footer generator | Yes |
| [build_report.py](build_report.py) | Release report generator | Yes |
| [generate_changed.py](generate_changed.py) | Regeneration of changed chapters with Kokoro-82M / `af_heart` | Yes |
| [verify_final.py](verify_final.py) | Final artifact verification | Yes |
| [METHOD.md](METHOD.md) | Provenance record: sources, pipeline, verification results | n/a (document) |

The generic narration text-QA linter and release gate is [`shared/audiobook-qa.py`](../../shared/audiobook-qa.py) - not compendium-specific, and shared with any audiobook built with this pipeline.

## Environment variables

Workspace paths are not hardcoded; the scripts read them from the environment:

`AUDIOBOOK_WORKSPACE`, `AUDIOBOOK_OUTPUT`, `AUDIOBOOK_QA_SCRIPT`, `KOKORO_TTS_BIN`, `RELEASE_REPORT`.

Private helper modules, the chapter-order JSON and the clean spoken-text directory are intentionally not published; see [METHOD.md](METHOD.md) §7.