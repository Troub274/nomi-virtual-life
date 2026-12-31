#!/usr/bin/env python3
"""Anya Reed example package: validate, preview, start or resume the uploader."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "package.json"
STATE = (ROOT.parent.parent / ".local-runs" / "anya"
         if ROOT.parent.name == "examples" else ROOT / ".local-runs" / "anya")
ENTRY = re.compile(r"(?m)^ENTRY (\d{4}) — (\d{4}-\d{2}-\d{2})\s*$")
SECTION = re.compile(r"(?m)^\[[^\]\n]+\]\s*$")


def verify(skip_validation=False):
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    expected = ["knowledge/Anya_Reed_Canon.txt"] + [
        f"journal/Anya_Reed_Volume_{i:02d}.txt" for i in range(1, 11)]
    if cfg["nomi"] != "Anya" or cfg["inputs"] != expected:
        raise ValueError("The package input list or Nomi name has changed.")
    all_ids = []
    for i, relative in enumerate(cfg["inputs"]):
        p = (ROOT / relative).resolve()
        if ROOT.resolve() not in p.parents or not p.is_file():
            raise ValueError("Invalid package input: " + relative)
        if skip_validation:
            continue
        text = p.read_text(encoding="utf-8-sig")
        if i == 0:
            if not all(x in text for x in ("Type: Knowledge", "Source: Anya",
                                          "Process Every: 1", "Header Every: 1")):
                raise ValueError("Canon headers are missing or changed.")
            continue
        ids = [int(m[1]) for m in ENTRY.finditer(text)]
        if ids != list(range((i - 1) * 300 + 1, i * 300 + 1)):
            raise ValueError("Unexpected diary numbering: " + relative)
        all_ids.extend(ids)
        for part in SECTION.split(text)[1:]:
            if not all(x in part for x in ("Type: Journal", "Process Every: 5",
                                            "Header Every: 10")):
                raise ValueError("Incorrect journal headers: " + relative)
            source = re.search(r"(?m)^Source: (.+)$", part)
            segment_ids = [int(m[1]) for m in ENTRY.finditer(part)]
            if not segment_ids or not source:
                raise ValueError("Missing source or entries: " + relative)
            expected_source = "Elena Reed" if segment_ids[-1] <= 1053 else "Anya"
            if source[1] != expected_source or (segment_ids[0] <= 1053 < segment_ids[-1]):
                raise ValueError("Narrator boundary is incorrect: " + relative)
    if skip_validation:
        return cfg
    if all_ids != list(range(1, 3001)):
        raise ValueError("The package does not contain all 3,000 entries in order.")
    maps = list((ROOT / "mind_map").glob("*.txt"))
    if len(maps) != 19 or any(len(p.read_text(encoding="utf-8")) >= 10000 for p in maps):
        raise ValueError("Expected 19 mind-map files under 10,000 characters.")
    manifest = ROOT / "SHA256SUMS.txt"
    if manifest.is_file():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if not line:
                continue
            expected_hash, filename = line.split("  ", 1)
            path = (ROOT / filename).resolve()
            if ROOT.resolve() not in path.parents or not path.is_file():
                raise ValueError(f"Missing manifest file: {filename}")
            if hashlib.sha256(path.read_bytes()).hexdigest() != expected_hash:
                raise ValueError(f"File differs from the published package: {filename}")
    return cfg


def find_uploader(explicit):
    if explicit:
        candidates = [Path(explicit).expanduser()]
    elif os.environ.get("NOMI_UPLOADER_PATH"):
        candidates = [Path(os.environ["NOMI_UPLOADER_PATH"]).expanduser()]
    else:
        candidates = [
            ROOT.parent.parent / "uploader" / "nomi-uploader.py",
            Path.cwd() / "uploader" / "nomi-uploader.py",
            Path.cwd() / "nomi-uploader.py",
            ROOT / "nomi-uploader.py",
            ROOT.parent / "NomiUploader-Python-CLI" / "nomi-uploader.py",
        ]
    for p in candidates:
        if p.is_dir():
            p = p / "nomi-uploader.py"
        if p.is_file() and p.with_name("legacy_v085.py").is_file():
            return p.resolve()
    raise ValueError("Could not find the uploader and legacy_v085.py together. "
                     "Use --uploader PATH/nomi-uploader.py.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--uploader", help="Path to installed nomi-uploader.py (or its directory)")
    mode = ap.add_mutually_exclusive_group()
    for action in ("dry-run", "status", "resume", "restart", "verify-only", "config"):
        mode.add_argument("--" + action, action="store_true")
    ap.add_argument("--user", help="Your Nomi.ai display name, optional for this package")
    ap.add_argument("--reply-destination", choices=("private", "room"),
                    help="New room uploads default to private reflections")
    ap.add_argument("--chunk-chars", type=int,
                    help="New upload size; defaults to 750 to match v1.4i.9")
    ap.add_argument("--delay", type=float, help="Optional delay between requests (seconds)")
    ap.add_argument("--skip-validation", action="store_true",
                    help="Skip content, asset and checksum checks for this run only")
    ns = ap.parse_args()
    if ns.verify_only and ns.skip_validation:
        ap.error("--verify-only cannot be combined with --skip-validation")
    try:
        if ns.verify_only:
            verify()
            print("Verified: 3,000 dated journal entries, 19 dossiers, ordered input files and hashes.")
            return 0
        uploader = find_uploader(ns.uploader)
        if ns.config:
            return subprocess.call([sys.executable, str(uploader), "--config"])
        state = STATE
        checkpoint = state / "checkpoint.jsonl"
        completion = state / "completed.json"
        replies = state / "replies.txt"
        cmd = [sys.executable, str(uploader), "--checkpoint", str(checkpoint),
               "--completion", str(completion), "--replies", str(replies)]
        if ns.status:
            if not checkpoint.is_file():
                print("No Anya upload checkpoint yet.")
                return 0
            return subprocess.call(cmd + ["--status"])
        cfg = verify(skip_validation=ns.skip_validation)
        started = checkpoint.is_file() and checkpoint.stat().st_size > 0
        if ns.resume and not started:
            raise ValueError("No Anya checkpoint exists to resume.")
        if started and completion.exists() and not ns.dry_run and not ns.restart and not ns.resume:
            print("Anya's previous run is complete. Use --status; --restart starts a new run.")
            return 0
        resuming = ns.resume or (started and not ns.dry_run and not ns.restart)
        if resuming:
            if ns.reply_destination is not None or ns.chunk_chars is not None or ns.user is not None:
                raise ValueError("Resume retains the original Nomi, name, chunk budget and destination.")
            cmd += ["--resume", "--easy"]
        else:
            if ns.restart and started and not completion.exists():
                raise ValueError("Unfinished checkpoint exists. Use --resume instead.")
            chars = ns.chunk_chars if ns.chunk_chars is not None else 750
            if not 150 <= chars <= 1000:
                raise ValueError("Chunk size must be 150–1000 characters.")
            cmd += ["--date-format", cfg["date_format"], "--chunk-chars", str(chars),
                    "--upload-destination", "room",
                    "--reply-destination", ns.reply_destination or "private"]
            if ns.user:
                cmd += ["--user", ns.user]
            if ns.dry_run:
                cmd += ["--dry-run", "--nomi", cfg["nomi"]]
            cmd += [str(ROOT / p) for p in cfg["inputs"]]
        if ns.delay is not None:
            if ns.delay < 0:
                raise ValueError("Delay must be nonnegative.")
            cmd += ["--delay", str(ns.delay)]
        if not ns.dry_run:
            state.mkdir(parents=True, exist_ok=True)
        return subprocess.call(cmd)
    except (ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
