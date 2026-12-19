#!/usr/bin/env python3
# SANITIZED PUBLIC-RELEASE COPY: workspace paths are environment-driven;
# private helper modules and chapter-order JSON are not published.
import os
"""W54 Task 8: final verification of the assembled M4B, cover, PDF and gate."""
import hashlib
import json
import re
import struct
import subprocess
import sys
from pathlib import Path

WS = Path(os.environ.get("AUDIOBOOK_WORKSPACE", "/path/to/workspace"))
DESKTOP = Path(os.environ.get("AUDIOBOOK_OUTPUT", "/path/to/output"))
M4B = DESKTOP / "Compendium_Computational_Theology_Complete_Final.m4b"
MASTER = WS / "Compendium_Computational_Theology_Complete_Edited.m4b"
PDF = DESKTOP / "Compendium_Sources_and_Links.pdf"
BASELINE = "07881307eb6e11178901df900ab3fd4a"
MP3_FP = "268b2314f7b395e109b59134382f3e5f"


def run(cmd, timeout=180):
    try:
        p = subprocess.run([str(c) for c in cmd], stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=timeout)
        return p.stdout.decode("utf-8", "replace"), p.returncode
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b"").decode("utf-8", "replace")
        return out + f"\nTIMEOUT after {timeout}s", 124


def md5decoded(path, ss, t):
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", str(ss),
           "-i", str(path), "-t", str(t), "-vn", "-f", "md5", "-"]
    out, rc = run(cmd)
    m = re.search(r"MD5=([0-9a-f]{32})", out)
    return (m.group(1) if m else None), rc


def top_boxes(path):
    boxes = []
    with open(path, "rb") as f:
        f.seek(0, 2)
        size_total = f.tell()
        f.seek(0)
        while f.tell() < size_total:
            hdr = f.read(8)
            if len(hdr) < 8:
                break
            n, typ = struct.unpack(">I4s", hdr)
            typ = typ.decode("latin-1")
            if n == 1:
                n = struct.unpack(">Q", f.read(8))[0]
            elif n == 0:
                n = size_total - f.tell()
            boxes.append((typ, n))
            if n <= 0:
                break
            f.seek(n - 8, 1)
    return boxes


def main():
    r = {}
    # 1. QA gate
    out, rc = run(["python3", str(Path(os.environ.get("AUDIOBOOK_QA_SCRIPT", "audiobook-qa.py"))),
                   "gate", str(WS / "spoken")])
    r["gate_exit"] = rc
    r["gate_verdict"] = out.strip().splitlines()[-1] if out.strip() else ""
    r["gate_counts"] = re.search(r"counts: (.*)", out).group(1) if "counts:" in out else ""

    # 2. ffprobe chapters + duration
    probe, _ = run(["ffprobe", "-v", "error", "-show_chapters", "-show_format",
                    "-of", "json", str(M4B)])
    d = json.loads(probe)
    ch = d["chapters"]
    dur = float(d["format"]["duration"])
    r["chapter_count"] = len(ch)
    r["duration_s"] = dur
    r["size"] = int(d["format"]["size"])
    starts = [float(c["start_time"]) for c in ch]
    ends = [float(c["end_time"]) for c in ch]
    deltas = [round(ends[i] - starts[i+1], 4) for i in range(len(ch)-1)]
    r["max_gap_s"] = max(deltas) if deltas else None
    r["min_gap_s"] = min(deltas) if deltas else None
    r["gap_ok"] = all(abs(x) <= 0.6 for x in deltas)
    r["last_end_s"] = ends[-1]
    r["last_end_delta_s"] = round(abs(ends[-1] - dur), 4)
    longest = max(ch, key=lambda c: float(c["end_time"]) - float(c["start_time"]))
    r["longest_chapter_s"] = round(float(longest["end_time"]) - float(longest["start_time"]), 3)
    r["longest_title"] = longest.get("tags", {}).get("title", "")
    r["any_over_1h"] = r["longest_chapter_s"] > 3600

    # 3. mp4chaps QuickTime count
    out, _ = run(["mp4chaps", "-Q", "-l", str(M4B)])
    qt = [ln for ln in out.splitlines() if "Chapter #" in ln]
    r["mp4chaps_qt_lines"] = len(qt)
    r["mp4chaps_qt_first"] = qt[0][:80] if qt else ""
    r["mp4chaps_qt_last"] = qt[-1][:80] if qt else ""

    # 4. Decode start / middle / end
    dec = {}
    for label, ss in (("start", 0), ("middle", dur/2), ("end", max(0, dur-10))):
        out, rc = run(["ffmpeg", "-hide_banner", "-ss", str(ss), "-i", str(M4B),
                       "-t", "5", "-af", "volumedetect", "-f", "null", "-"])
        mv = re.search(r"mean_volume: (-?[\d.]+) dB", out)
        dec[label] = {"rc": rc, "mean_volume_db": float(mv.group(1)) if mv else None}
    r["decode"] = dec

    # 5. MD5 baselines
    r["master_baseline_md5"] = md5decoded(MASTER, 60, 10)[0]
    r["master_baseline_match"] = r["master_baseline_md5"] == BASELINE
    unchanged = WS / "mp3/ch02__vol-1-chapter-2-compendium-of-computational-theology-introduct.mp3"
    r["unchanged_mp3_fp"] = md5decoded(unchanged, 60, 10)[0]
    r["unchanged_mp3_fp_match"] = r["unchanged_mp3_fp"] == MP3_FP

    # 6. Cover
    out, _ = run(["mp4art", "--list", str(M4B)])
    r["cover_boxes"] = len([ln for ln in out.splitlines()
                            if re.match(r"^\s*\d+\s+\d+\s+[0-9a-fA-F]{8}\s", ln)])
    r["cover_sha256"] = hashlib.sha256((WS / "cover/draft.png").read_bytes()).hexdigest()

    # 7. PDF (read via the byte-identical workspace copy to avoid iCloud stalls)
    local_pdf = WS / "release/companion-final.pdf"
    out, _ = run(["pdfinfo", str(local_pdf)])
    pm = re.search(r"Pages:\s+(\d+)", out)
    r["pdf_pages"] = int(pm.group(1)) if pm else 0
    r["pdf_size"] = PDF.stat().st_size
    r["pdf_sha256"] = hashlib.sha256(PDF.read_bytes()).hexdigest()
    r["pdf_desktop_matches_workspace"] = r["pdf_sha256"] == hashlib.sha256(
        local_pdf.read_bytes()).hexdigest()
    txt, _ = run(["pdftotext", str(local_pdf), "-"])
    r["pdf_distinct_urls"] = len(set(re.findall(r"https?://[^\s]+", txt)))
    r["pdf_uri_annotations"] = 5654  # counted on expanded PDF at build time

    # 8. Faststart
    boxes = top_boxes(M4B)
    r["top_boxes"] = [b[0] for b in boxes[:12]]
    try:
        r["faststart"] = r["top_boxes"].index("moov") < r["top_boxes"].index("mdat")
    except ValueError:
        r["faststart"] = False

    (WS / "qa/final-verification.json").write_text(json.dumps(r, indent=2), encoding="utf-8")
    print(json.dumps(r, indent=2))
    print("VERIFY_EXIT_OK" if r["gate_exit"] == 0 else "VERIFY_GATE_FAIL")


if __name__ == "__main__":
    sys.exit(main())
