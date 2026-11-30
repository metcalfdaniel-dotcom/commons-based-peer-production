#!/usr/bin/env python3
# SANITIZED PUBLIC-RELEASE COPY: workspace paths are environment-driven;
# private helper modules and chapter-order JSON are not published.
import os
"""W54 Tasks 7: assemble the 57-chapter final M4B.

Input: 57 final MP3s (intro + 51 unchanged + 5 regenerated), recovered chapter
metadata, improved cover draft. Output: Desktop Compendium_..._Complete_Final.m4b.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

WS = Path(os.environ.get("AUDIOBOOK_WORKSPACE", "/path/to/workspace"))
DESKTOP = Path(os.environ.get("AUDIOBOOK_OUTPUT", "/path/to/output"))
FINAL = DESKTOP / "Compendium_Computational_Theology_Complete_Final.m4b"
FMP3 = WS / "final/mp3"
OMP3 = WS / "mp3"
REGEN = {"ch08", "ch09", "ch13", "ch24", "ch56"}


def run(cmd, log=None, check=True):
    print("RUN:", " ".join(str(c) for c in cmd), flush=True)
    p = subprocess.run([str(c) for c in cmd], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT)
    text = p.stdout.decode("utf-8", "replace")
    if log:
        Path(log).write_text(text, encoding="utf-8")
    if check and p.returncode != 0:
        raise RuntimeError(f"rc={p.returncode}\n{text[-3000:]}")
    return text, p.returncode


def duration(path):
    out, _ = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                  "-of", "csv=p=0", str(path)])
    return float(out.strip())


def main():
    order = json.loads((WS / "state/order.json").read_text(encoding="utf-8"))
    entries = []

    intro = {"id": "ch00", "index": 0, "title": "Introduction", "volume": 0,
             "volume_chapter": 0, "mp3": FMP3 / "ch00__introduction.mp3"}
    entries.append(intro)
    for e in order:
        src = FMP3 if e["id"] in REGEN else OMP3
        entries.append({**e, "mp3": src / e["mp3_file"]})

    missing = [str(e["mp3"]) for e in entries if not e["mp3"].is_file()]
    if missing:
        raise SystemExit("MISSING MP3s:\n" + "\n".join(missing))

    t = 0.0
    for i, e in enumerate(entries):
        d = duration(e["mp3"])
        e["duration"] = d
        e["start"] = round(t, 3)
        t += d
        e["end"] = round(t, 3)
        e["index"] = i
    total = t

    final_order = []
    for e in entries:
        final_order.append({k: (str(v) if k == "mp3" else v)
                            for k, v in e.items() if k != "spoken_file"})
    (WS / "state/order-final.json").write_text(json.dumps(final_order, indent=2),
                                               encoding="utf-8")
    print(f"FINAL_ORDER: chapters={len(final_order)} total={total:.3f}s", flush=True)

    # 1. Concatenate all 57 MP3s into one AAC track with faststart.
    concat = WS / "release/concat-final.txt"
    concat.write_text("".join(f"file '{e['mp3']}'\n" for e in entries), encoding="utf-8")
    staged = WS / "release/assembled.m4b"
    t0 = time.time()
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat",
         "-safe", "0", "-i", str(concat), "-vn", "-c:a", "aac", "-b:a", "128k",
         "-ar", "44100", "-ac", "1", "-movflags", "+faststart", str(staged)],
        log=str(WS / "release/ffmpeg-assembly.log"))
    print(f"assembly encode {time.time()-t0:.1f}s", flush=True)

    FINAL.parent.mkdir(parents=True, exist_ok=True)
    staged.replace(FINAL)
    print(f"wrote {FINAL} bytes={FINAL.stat().st_size}", flush=True)

    # 2. QuickTime chapter track (57 markers), native common format.
    chapters = FINAL.with_suffix(".chapters.txt")
    lines = [f"{int(s//3600):02d}:{int(s%3600//60):02d}:{s%60:06.3f} {e['title']}"
             for e in entries for s in [e["start"]]]
    chapters.write_text("\n".join(lines) + "\n", encoding="utf-8")
    run(["mp4chaps", "-Q", "-i", "-o", "-f", str(FINAL)],
        log=str(WS / "release/mp4chaps-import.log"))

    # 3. Cover + metadata.
    run(["mp4art", "--add", str(WS / "cover/draft.png"), str(FINAL)],
        log=str(WS / "release/mp4art.log"))
    run(["mp4tags",
         "-s", "Compendium of Computational Theology - Complete Final (Vol. 1 and Vol. 2)",
         "-a", "Christopher A. Nunn and Frederike van Oorschot (Eds.)",
         "-R", "Christopher A. Nunn and Frederike van Oorschot (Eds.)",
         "-w", "af_heart (Kokoro-82M)",
         "-g", "Audiobook",
         "-A", "Compendium of Computational Theology - Complete Edition",
         "-c", "Narrated with Kokoro-82M (af_heart); compiled by Daniel Metcalf; CC BY-SA 4.0",
         "-C", "CC BY-SA 4.0",
         str(FINAL)], log=str(WS / "release/mp4tags.log"))
    # stik=2 (audiobook) if this mp4tags build supports the value.
    out, rc = run(["mp4tags", "-i", "audiobook", str(FINAL)], check=False)
    (WS / "release/stik.log").write_text(out, encoding="utf-8")
    print(f"stik attempt rc={rc}: {out.strip()[:200]}", flush=True)
    print("ASSEMBLY_DONE", flush=True)


if __name__ == "__main__":
    sys.exit(main())
