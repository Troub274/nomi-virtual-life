#!/usr/bin/env python3
"""Olena Kovalenko example package: validate, preview, start or resume the uploader."""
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
STATE = (ROOT.parent.parent / ".local-runs" / "olena"
         if ROOT.parent.name == "examples" else ROOT / ".local-runs" / "olena")
ENTRY = re.compile(r"(?m)^ENTRY (\d{4}) — (\d{4}-\d{2}-\d{2})\s*$")
SECTION = re.compile(r"(?m)^\[[^\]\n]+\]\s*$")


def verify(skip_validation=False):
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    expected = [
        "setup/Olena_01_Canon.txt",
        "setup/Olena_02_Health_History.txt",
        "setup/Olena_03_TV_Interview.txt",
    ] + [f"journals/Olena_Kovalenko_Volume_{i:02d}.txt" for i in range(1, 27)]
    if cfg["nomi"] != "Olena" or cfg["inputs"] != expected:
        raise ValueError("The package input list or Nomi name has changed.")
    all_ids = []
    for i, relative in enumerate(cfg["inputs"]):
        p = (ROOT / relative).resolve()
        if ROOT.resolve() not in p.parents or not p.is_file():
            raise ValueError("Invalid package input: " + relative)
        if skip_validation:
            continue
        text = p.read_text(encoding="utf-8-sig")
        if i < 3:
            if not all(x in text for x in ("Type: Knowledge", "Source: Olena Kovalenko",
                                          "Process Every: 1", "Header Every: 1")):
                raise ValueError("Knowledge headers are missing or changed.")
            continue
        if not all(x in text for x in ("Type: Journal", "Source: Olena Kovalenko",
                                       "Process Every: 5", "Header Every: 10")):
            raise ValueError("Incorrect journal headers: " + relative)
        ids = [int(m[1]) for m in ENTRY.finditer(text)]
        if not ids:
            raise ValueError("Journal contains no entries: " + relative)
        all_ids.extend(ids)
    if skip_validation:
        return cfg
    if all_ids != list(range(1, 2001)):
        raise ValueError("The package does not contain all 2,000 entries in order.")
    maps = list((ROOT / "mind_maps").glob("*.txt"))
    if len(maps) != 5 or any(len(p.read_text(encoding="utf-8")) > 10000 for p in maps):
        raise ValueError("Expected five mind-map files under 10,000 characters.")
    if len(list((ROOT / "reference" / "avatar").glob("*.webp"))) != 8:
        raise ValueError("Expected eight character portraits.")
    if len(list((ROOT / "voices").glob("*.mp3"))) != 3:
        raise ValueError("Expected three voice samples.")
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
                    help="New upload size; defaults to the manifest budget of 1000")
    ap.add_argument("--delay", type=float, help="Optional delay between requests (seconds)")
    ap.add_argument("--skip-validation", action="store_true",
                    help="Skip content, asset and checksum checks for this run only")
    ns = ap.parse_args()
    if ns.verify_only and ns.skip_validation:
        ap.error("--verify-only cannot be combined with --skip-validation")
    try:
        if ns.verify_only:
            verify()
            print("Verified: 2,000 dated journal entries, five dossiers, eight portraits, three voices, ordered input files and hashes.")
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
                print("No Olena upload checkpoint yet.")
                return 0
            return subprocess.call(cmd + ["--status"])
        cfg = verify(skip_validation=ns.skip_validation)
        started = checkpoint.is_file() and checkpoint.stat().st_size > 0
        if ns.resume and not started:
            raise ValueError("No Olena checkpoint exists to resume.")
        if started and completion.exists() and not ns.dry_run and not ns.restart and not ns.resume:
            print("Olena's previous run is complete. Use --status; --restart starts a new run.")
            return 0
        resuming = ns.resume or (started and not ns.dry_run and not ns.restart)
        if resuming:
            if ns.reply_destination is not None or ns.chunk_chars is not None or ns.user is not None:
                raise ValueError("Resume retains the original Nomi, name, chunk budget and destination.")
            cmd += ["--resume", "--easy"]
        else:
            if ns.restart and started and not completion.exists():
                raise ValueError("Unfinished checkpoint exists. Use --resume instead.")
            chars = ns.chunk_chars if ns.chunk_chars is not None else cfg["chunk_chars"]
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

