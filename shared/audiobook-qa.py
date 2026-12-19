#!/usr/bin/env python3
# SANITIZED PUBLIC-RELEASE COPY: workspace paths are environment-driven;
# private helper modules and chapter-order JSON are not published.
"""audiobook-qa.py — deterministic text-QA linter + release gate for audiobook narration.

Stdlib only. Named checks, exact file:line + snippet for every finding, JSON report,
and a hard release gate.

Usage:
    python3 audiobook-qa.py lint <dir> [--json out.json] [--allowlist allow.json]
    python3 audiobook-qa.py gate <dir> [--json out.json] [--allowlist allow.json]

Checks:
    REVERSED_TEXT   runs of >=6 single-letter tokens separated by spaces (rotated-PDF garble)
    URL_LIKE        URLs, word.tld domains, doi:, bare DOIs, ORCID, "accessed" strings
    FOOTNOTE_FRAG   "cessed:", [n] markers, superscript digits glued to words, orphan note lines
    BYLINE_ORPHAN   known author bylines standing alone mid-chapter
    DANGLING_TEXT   dangling "like ."/"of ."/empty quotes; lowercase fragment after blank line
    TRUNCATION      last non-empty line not ending in . ! ? ” ]

Hard gates: REVERSED_TEXT == 0 and URL_LIKE == 0.
Soft checks must be 0 or explicitly allowlisted (allow.json: {"FILE": {"CHECK": [line, ...]}}).

Exit codes: 0 = PASS, 1 = hard-gate failure, 2 = unallowlisted soft findings, 3 = usage/IO error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VERSION = "1.0.0"
CHECKS = ("REVERSED_TEXT", "URL_LIKE", "FOOTNOTE_FRAG", "BYLINE_ORPHAN",
          "DANGLING_TEXT", "TRUNCATION")
HARD = ("REVERSED_TEXT", "URL_LIKE")

# ---------------------------------------------------------------- patterns ---
# >=6 single-letter tokens separated by spaces, on one line.
SINGLE_LETTER_RUN = re.compile(r"(?:\b[A-Za-z](?:\s+|$)){5,}\b[A-Za-z]\b")

URL_PATTERNS = [
    ("scheme", re.compile(r"https?://\S+", re.I)),
    ("www", re.compile(r"\bwww\.[^\s<>\"')\]]+", re.I)),
    ("domain", re.compile(
        r"\b[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\."
        r"(?:org|com|net|edu|gov|int|eu|info|biz|uk|ch|at|us|it|fr|nl|io|ai|de)\d*\b", re.I)),
    ("doi_label", re.compile(r"\b(?:doi|urn|url)\s*:", re.I)),
    ("bare_doi", re.compile(r"\b10\.\d{4,9}/\S+", re.I)),
    ("orcid", re.compile(r"\borcid\b", re.I)),
    ("accessed", re.compile(r"\b(?:last\s+)?accessed\s*:", re.I)),
    ("last_accessed", re.compile(r"\blast\s+accessed\b", re.I)),
]

FOOTNOTE_PATTERNS = [
    ("cessed", re.compile(r"\bcessed\s*:", re.I)),
    ("bracket_note", re.compile(r"\[\d{1,3}\]")),
    ("superscript_glued", re.compile(r"\b[A-Za-z]{3,}\d{1,2}\b")),
    # Numbered section headings ("1. Title") are legitimate; only bare-number notes.
    ("orphan_note", re.compile(r"^\s*\d{1,2}\s+[A-Za-z(\[]")),
]

AUTHORS = {
    "Frederike van Oorschot", "Christopher A. Nunn", "Michael Piotrowski", "Erin Raffety",
    "Daniel Stökl Ben Ezra", "Hubertus Kohle", "Christof Weiß", "Manuel Burghardt",
    "William Mattingly", "Fotis Jannidis", "Caitlin Burge", "Alexander Lasch",
    "Evelyn Gius", "Melanie Althage", "Rachele Sprugnoli", "Julia Nantke",
    "Matthew Wilkens", "Janelle Peters", "Annette von Stockhausen", "Ulrike Wuttke",
    "Caroline T. Schroeder", "Jochen Apel", "Johanna Gröpler", "Ulrike Henny-Krahmer",
    "Clifford Anderson", "Kevin Wunsch", "Brandon Watson", "Ralph Ewerth",
    "Johanna Gröpler, Margret Mundorf and Nicolaus Wilder",
    "Manuel Burghardt, John Bateman, Eric Müller-Budack and Ralph Ewerth",
}
BYLINE_AND = re.compile(r"^[A-Z][\wÄÖÜäöüß.'\-]+(?:\s+[A-Z][\wÄÖÜäöüß.'\-]+){0,4}"
                        r"(?:,\s*[A-Z][\wÄÖÜäöüß.'\-]+(?:\s+[A-Z][\wÄÖÜäöüß.'\-]+){0,4})*"
                        r"\s+and\s+[A-Z][\wÄÖÜäöüß.'\-]+(?:\s+[A-Z][\wÄÖÜäöüß.'\-]+){0,4}$")

DANGLING_TAIL = re.compile(r"(?:\b(?:like|of|the|a|an|and|to|in|with|from|by|is|are)\s*\.|“”|\"\")[\"'”]?\s*$")
COMMON_WORDS = set(
    "the and of to in a is that for it as was with on be are this by from at or an which one "
    "has have had but not what all were we when your can said there use an each which their "
    "been more will about than into them only other some could new time these two may then do "
    "first any my now such like our over man me even most made after also did many before must "
    "through back years where much your way well down should because each just those people mr "
    "how too little state good very make world still own see men work long get here between both "
    "life being under never day same another know while last might us great old year off come since "
    "against go came right used take three".split()
)


def snippet(line: str, limit: int = 160) -> str:
    s = line.strip()
    return s if len(s) <= limit else s[: limit - 3] + "..."


def reversed_confidence(run: str) -> tuple[float, str]:
    """Reverse the run and score how word-like the result is."""
    letters = [c for c in run if c.isalpha()]
    rev = "".join(reversed(letters)).lower()
    hits = sum(1 for w in COMMON_WORDS if len(w) >= 3 and w in rev)
    alpha = sum(1 for c in rev if c.isalpha()) / max(1, len(rev))
    vowels = sum(1 for c in rev if c in "aeiou") / max(1, len(rev))
    score = min(1.0, hits * 0.3 + alpha * 0.3 + (0.2 if 0.25 <= vowels <= 0.55 else 0.0))
    label = "high" if (hits >= 2 or (hits >= 1 and len(rev) >= 12)) else "medium"
    return round(score, 2), label


def is_reversed_line(line: str) -> bool:
    """A line dominated by single-letter tokens (rotated-PDF letter spill)."""
    toks = line.split()
    if len(toks) < 6:
        return False
    single = sum(1 for t in toks if len(t) == 1 and t.isalpha())
    return single / len(toks) >= 0.6


def lint_file(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.split("\n")
    name = path.name
    findings: list[dict] = []

    def add(check: str, lineno: int, line: str, detail: str = "", confidence: str = "") -> None:
        findings.append({
            "check": check, "file": name, "line": lineno,
            "snippet": snippet(line), "detail": detail, "confidence": confidence,
        })

    # ---- REVERSED_TEXT (line-level runs, plus whole-line spill) -------------
    for i, line in enumerate(lines, 1):
        if is_reversed_line(line):
            score, label = reversed_confidence(line)
            add("REVERSED_TEXT", i, line, f"single-letter run ({len(line.split())} tokens)", label)
            continue
        for m in SINGLE_LETTER_RUN.finditer(line):
            run = m.group(0)
            score, label = reversed_confidence(run)
            add("REVERSED_TEXT", i, line, f"run={snippet(run, 80)!r}", label)

    # ---- URL_LIKE ----------------------------------------------------------
    for i, line in enumerate(lines, 1):
        for label, pat in URL_PATTERNS:
            for m in pat.finditer(line):
                add("URL_LIKE", i, line, f"{label}={snippet(m.group(0), 60)!r}")

    # ---- FOOTNOTE_FRAG -----------------------------------------------------
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        for label, pat in FOOTNOTE_PATTERNS:
            if label == "orphan_note":
                # Only flag short numbered lines that are not real chapter headings.
                if pat.match(line) and len(stripped) < 100 and not stripped.endswith("."):
                    add("FOOTNOTE_FRAG", i, line, f"{label}={snippet(stripped, 70)!r}")
            elif label == "superscript_glued":
                for m in pat.finditer(line):
                    tok = m.group(0)
                    # avoid common legitimate words ending in digits (COVID19, etc.)
                    if tok.lower() not in {"covid19", "covid19"}:
                        add("FOOTNOTE_FRAG", i, line, f"{label}={tok!r}")
            else:
                for m in pat.finditer(line):
                    add("FOOTNOTE_FRAG", i, line, f"{label}={snippet(m.group(0), 60)!r}")

    # ---- BYLINE_ORPHAN -----------------------------------------------------
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if i <= 3 or not s:
            continue
        if s in AUTHORS or (len(s) < 90 and BYLINE_AND.match(s)):
            add("BYLINE_ORPHAN", i, line, "standalone author byline mid-chapter")

    # ---- DANGLING_TEXT -----------------------------------------------------
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if not s:
            continue
        if DANGLING_TAIL.search(s):
            add("DANGLING_TEXT", i, line, "dangling tail")
        prev_blank = i > 1 and not lines[i - 2].strip()
        if prev_blank and s[0].islower() and len(s) < 100 and not s.startswith(("http", "doi")):
            add("DANGLING_TEXT", i, line, "lowercase fragment after blank line")

    # ---- TRUNCATION --------------------------------------------------------
    last = max((i for i, l in enumerate(lines, 1) if l.strip()), default=0)
    if last:
        tail = lines[last - 1].rstrip()
        if not tail.endswith((".", "!", "?", "”", "]")):
            add("TRUNCATION", last, lines[last - 1], "chapter does not end in terminal punctuation")

    return findings


def load_allowlist(path: str | None) -> dict:
    if not path:
        return {}
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def is_allowlisted(f: dict, allow: dict) -> bool:
    return f["line"] in allow.get(f["file"], {}).get(f["check"], [])


def summarize(findings: list[dict], allow: dict) -> dict:
    counts = {c: 0 for c in CHECKS}
    per_file: dict[str, dict[str, int]] = {}
    hard_fail = 0
    soft_unallowlisted = 0
    for f in findings:
        counts[f["check"]] += 1
        per_file.setdefault(f["file"], {c: 0 for c in CHECKS})
        per_file[f["file"]][f["check"]] += 1
        if f["check"] in HARD:
            hard_fail += 1
        elif not is_allowlisted(f, allow):
            soft_unallowlisted += 1
    if hard_fail:
        verdict, code = "FAIL", 1
    elif soft_unallowlisted:
        verdict, code = "FAIL", 2
    else:
        verdict, code = "PASS", 0
    return {
        "counts": counts, "per_file": per_file,
        "hard_gate_fail": bool(hard_fail), "soft_unallowlisted": soft_unallowlisted,
        "verdict": verdict, "exit_code": code,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("lint", "gate"))
    ap.add_argument("dir", help="directory of .txt narration files")
    ap.add_argument("--json", dest="json_out", help="write full JSON report here")
    ap.add_argument("--allowlist", help="JSON allowlist of soft findings")
    args = ap.parse_args()

    root = Path(args.dir).expanduser()
    if not root.is_dir():
        print(f"ERROR: not a directory: {root}", file=sys.stderr)
        return 3
    allow = load_allowlist(args.allowlist)

    findings: list[dict] = []
    files = sorted(p for p in root.rglob("*.txt") if p.is_file())
    for p in files:
        try:
            findings.extend(lint_file(p))
        except OSError as e:
            print(f"ERROR reading {p}: {e}", file=sys.stderr)
            return 3

    summary = summarize(findings, allow)
    report = {
        "tool": "audiobook-qa.py", "version": VERSION, "command": args.command,
        "dir": str(root), "files_scanned": len(files),
        "hard_checks": list(HARD), "all_checks": list(CHECKS),
        "findings": findings, **summary,
    }
    if args.json_out:
        out = Path(args.json_out).expanduser()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    # Human-readable output
    print(f"audiobook-qa.py v{VERSION} — {args.command} {root}")
    print(f"files scanned: {len(files)}   findings: {len(findings)}")
    print("-" * 72)
    for f in findings:
        mark = "A" if is_allowlisted(f, allow) and f["check"] not in HARD else " "
        print(f"[{mark}] {f['check']:<15} {f['file']}:{f['line']}  "
              f"{f['confidence'] or f['detail']}")
        print(f"        {f['snippet']}")
    print("-" * 72)
    print("counts: " + "  ".join(f"{c}={summary['counts'][c]}" for c in CHECKS))
    print(f"hard gate: {'PASS' if not summary['hard_gate_fail'] else 'FAIL'}  "
          f"soft unallowlisted: {summary['soft_unallowlisted']}")
    print(f"VERDICT: {summary['verdict']} (exit {summary['exit_code']})")
    return summary["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
