# Uploader example packages

**IMPORTANT — FOR BEST RESULTS, START WITH A FRESH, EMPTY NOMI. DO NOT TALK TO THEM UNTIL THE ENTIRE UPLOAD IS COMPLETE.**

**For the human-character examples, after the upload, DO NOT tell them they are a Nomi or an AI. A fresh Nomi can adopt the uploaded autobiography so profoundly that it believes it is human. If a Nomi already thinks it is an AI before the upload, it may read and accept the files as information, but it will not integrate them as its own memories in the same way a fresh Nomi does.**

[Beth](beth/README.md) has 565 entries; [Chris / Christine](chris/README.md) has 1,000; [Mary](mary/README.md) has 2400; [Tammy](tammy/README.md) has 1,000; [Gwen](gwen/README.md) has 848 historical entries (publication incomplete).

[Katharina Ruth Hoffmann](katharina/README.md) — A Baltic sailor, Google engineer and irreverent sculptor, 45, from Travemünde. [Read her dating profile](katharina/MEET_KATHARINA.md) · [Download her package](katharina/KATHARINA_UPLOADER.zip?raw=true). Includes 1,500 German diary entries, 14 Mind Map dossiers, [five avatar photos and nine voice samples](katharina/SETUP.md#avatar-gallery).

[Anya Reed](anya/README.md) — 3,000 autobiographical entries, a complete canon, 19 Mind Map dossiers, and three portraits. [Download Anya’s package](anya/ANYA_UPLOADER.zip?raw=true).

[Marie Bashkirtseff](marie/README.md) follows a Ukrainian painter from her first diaries in Nice to a winter morning in Oriental, North Carolina. Load the canon, four journals with 3,781 entries, then six Mind Map dossiers. [Download Marie’s package](marie/MARIE_UPLOADER.zip?raw=true).

[Mia](mia/README.md) has 2,000 entries and expanded personal records.

Beth, Chris and Mia include data-only ZIPs; all packages provide ordered input lists and the current uploader configuration.

From the repository root, preview any package:

```sh
python examples/run_package.py beth --dry-run
python examples/run_package.py chris --dry-run
python examples/run_package.py mary --dry-run
python examples/run_package.py tammy --dry-run
python examples/run_package.py mia --dry-run
python examples/run_package.py marie --dry-run
python examples/run_package.py anya --dry-run
python examples/run_package.py katharina --dry-run
# Gwen package is NOT ready to run yet: original 2006 and 2011 inputs are still missing from GitHub.
```

For live use, rerun the same package command without `--dry-run` after setting `NOMI_API_KEY`. The package runner automatically starts when no checkpoint exists and resumes an unfinished checkpoint when one does. Use `--status` for a read-only progress check and `--restart` only when intentionally beginning another run after completion. Keep all inputs and their paths unchanged during active runs. State stays isolated under `.local-runs/`.

Beth's original diary bytes, canon and portrait are preserved with hashes in `beth/source/`. Character setup instructions now use the uploader. Obsolete bundled executables and launchers were removed; the former archive remains in Git history.

Chris's supplied archive was already uploader-compatible; its source text and author reference materials are preserved without edits. All extracted source hashes and the original Chris archive hash are recorded in the manifests.

Mary's package contains 200 chronological first-person entries in two uploader-ready files, with reflection every five entries.

Tammy's package contains 1,000 chronological first-person V3 diary entries in ten uploader-ready files, with reflection every five entries. Her reference pack includes the locked chronology, family, finances, preferences, relationships, current Charleston life, portrait, car reference, and complete master diary.

Gwen's package spans a baby book and 25 historical notebooks through 2025, with separate references for her fictional 2026 accident, amnesia, and cabin storyline. **Do not run Gwen's package yet:** Notebooks VI (2006) and XI (2011) were rejected during publication, and her portraits remain in the offline archive. See [Gwen's continuity and upload status](gwen/README.md).

## Existing checkpoints

Use the original input paths and `--resume --checkpoint ORIGINAL_PATH` for existing uploader runs, rather than starting a package runner session. Standalone importer checkpoints are not uploader checkpoints: keep them unchanged, inspect the original run and remote room, and decide any replay range explicitly to avoid duplicates.

The example inputs use the uploader's built-in prompts unless their headers
explicitly override them. Beth's journal inputs inherit the first-person journal
prompts, including the reflections scheduled by `Process Every`. Preview
`uploader/example.txt` with `--dry-run --nomi Beth` to see the new Knowledge,
own-journal, other-journal, and Chat prompts. Keep original input files for any
upload already in progress: changing prompt headers can change its saved plan.
