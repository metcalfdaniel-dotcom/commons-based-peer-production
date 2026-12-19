#!/usr/bin/env python3
# SANITIZED PUBLIC-RELEASE COPY: workspace paths are environment-driven;
# private helper modules and chapter-order JSON are not published.
import os
"""W54 Task 3: regenerate af_heart audio only for text-changed chapters.

Text-changed set: ch08/ch09/ch13/ch24 (93 reversed runs repaired in W53),
ch56 credits (dangling DOI fragment; rewritten for W54). ch00 intro generated
separately and already written to final/mp3/.

All intermediate WAVs are deleted after MP3 encoding to protect free space.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

WS = Path(os.environ.get("AUDIOBOOK_WORKSPACE", "/path/to/workspace"))
GEN = os.environ.get("KOKORO_TTS_BIN", "mlx_audio.tts.generate")
WORK = WS / "release/gen_work"
FINAL = WS / "final/mp3"
MANIFEST = WS / "release/generation-manifest.json"

TARGETS = ["ch08", "ch09", "ch13", "ch24", "ch56"]


def run(cmd, *, stdin_file=None, log=None):
    fh = open(stdin_file, "rb") if stdin_file else open("/dev/null", "rb")
    with fh:
        p = subprocess.run(cmd, stdin=fh, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
    if log:
        Path(log).write_bytes(p.stdout)
    if p.returncode != 0:
        raise RuntimeError(f"rc={p.returncode}: {' '.join(str(c) for c in cmd)}\n"
                           + p.stdout.decode("utf-8", "replace")[-2000:])
    return p.stdout.decode("utf-8", "replace")


def main():
    order = json.loads((WS / "state/order.json").read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in order}
    WORK.mkdir(parents=True, exist_ok=True)
    FINAL.mkdir(parents=True, exist_ok=True)
    results = []
    for cid in TARGETS:
        entry = by_id[cid]
        spoken = WS / "spoken" / entry["spoken_file"]
        d = WORK / cid
        d.mkdir(parents=True, exist_ok=True)
        wav = d / f"{cid}_.wav"
        mp3 = FINAL / entry["mp3_file"]
        print(f"[{cid}] start {time.strftime('%H:%M:%S')} chars={len(spoken.read_text(encoding='utf-8'))}", flush=True)
        t0 = time.time()
        run([str(GEN), "--model", "prince-canuma/Kokoro-82M", "--voice", "af_heart",
             "--speed", "1.0", "--output_path", str(d), "--file_prefix", f"{cid}_",
             "--join_audio"], stdin_file=str(spoken), log=str(d / "gen.log"))
        if not wav.exists():
            raise RuntimeError(f"{cid}: no joined WAV at {wav}")
        gen_s = time.time() - t0
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav),
             "-af", "loudnorm=I=-18:TP=-3:LRA=11", "-ar", "44100", "-ac", "1",
             "-c:a", "libmp3lame", "-b:a", "192k", str(mp3)],
            log=str(d / "loudnorm.log"))
        probe = run(["ffprobe", "-v", "error", "-show_entries",
                     "format=duration,size:stream=codec_name,sample_rate,channels",
                     "-of", "json", str(mp3)])
        info = json.loads(probe)
        fmt = info["format"]
        stream = info["streams"][0]
        assert stream["codec_name"] == "mp3" and int(stream["sample_rate"]) == 44100 \
            and int(stream["channels"]) == 1, info
        rec = {"id": cid, "spoken_file": entry["spoken_file"], "mp3_file": entry["mp3_file"],
               "chars": len(spoken.read_text(encoding="utf-8")), "gen_s": round(gen_s, 1),
               "duration_s": float(fmt["duration"]), "size": int(fmt["size"]),
               "sample_rate": int(stream["sample_rate"]), "channels": int(stream["channels"]),
               "voice": "af_heart", "loudnorm": "I=-18:TP=-3:LRA=11"}
        results.append(rec)
        wav.unlink()  # free space immediately
        MANIFEST.write_text(json.dumps(results, indent=2), encoding="utf-8")
        print(f"[{cid}] done {time.strftime('%H:%M:%S')} dur={rec['duration_s']:.3f}s "
              f"gen={rec['gen_s']:.1f}s size={rec['size']}", flush=True)
    print("ALL_CHANGED_CHAPTERS_DONE", flush=True)


if __name__ == "__main__":
    sys.exit(main())
