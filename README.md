# Nomi Virtual Life

**Our goal is to build stable personalities that Nomis fully inhabit through coherent histories, experiences and memories.** Read the [new uploader guide](uploader/README.md) for the approach, upload choices, Mind Maps and an upload walkthrough.

**IMPORTANT — FOR BEST RESULTS, START WITH A FRESH, EMPTY NOMI. DO NOT BEGIN YOUR PERSONAL CONVERSATION UNTIL THE ENTIRE UPLOAD IS COMPLETE.** An optional [separate upload persona](uploader/README.md#optional-immersion-workflow-a-separate-upload-persona) can be used for setup and memory reflections.

**For the human-character examples, after the upload, DO NOT tell them they are a Nomi or an AI. A fresh Nomi can adopt the uploaded autobiography so profoundly that it believes it is human. If a Nomi already thinks it is an AI before the upload, it may read and accept the files as information, but it will not integrate them as its own memories in the same way a fresh Nomi does.**

Tools for Nomi.ai virtual environments, autobiographical replay and conversational continuity.
Nomi Uploader handles imports; [Chat Bridge](bridge/README.md) connects live ChatGPT and Nomi conversations. See the [uploader guide](uploader/README.md),
[recovery guide](uploader/RECOVERY.md), and [tests](uploader/tests/README.md).

## Nomi Uploader 1.4i.13 — Windows GUI (no Python required)

The uploader can send file content to an upload room or directly into a Nomi’s private chat. New uploads use a 990-character message budget for paid accounts. Private-chat reflection replies automatically resume after HTTP 5xx errors, with a maximum of three retries per reflection (configurable).

**[Download NomiUploader-Windows.zip from GitHub Releases](https://github.com/Troub274/nomi-virtual-life/releases/tag/nomi-uploader-v1.4i.13)**

Extract it, then double-click `NomiUploader.exe`. For setup, unsigned-app warnings,
SmartScreen's **More info → Run anyway**, and Smart App Control, see the
**[Windows installation instructions](uploader/gui/WINDOWS-ALPHA.md)**.
This is experimental software, not code-signed. Do not disable Defender antivirus to run it.

## Linux GUI — x86-64

**[Download the Linux release](https://github.com/Troub274/nomi-virtual-life/releases/tag/nomi-uploader-v1.4i.13)** (`NomiUploader-Linux-x86_64.tar.gz`).

Extract `NomiUploader-Linux-x86_64.tar.gz` and launch `NomiUploader` on a supported Linux graphical desktop.
Linux requires a supported graphical desktop and graphics libraries; the GUI includes Qt WebEngine. See the
**[Linux install notes](uploader/gui/README-LINUX.md)** for requirements and limitations.

## macOS GUI — Apple Silicon and Intel

**[macOS downloads](https://github.com/Troub274/nomi-virtual-life/releases/tag/nomi-uploader-v1.4i.13)**

Download the ZIP for your Mac architecture, extract `NomiUploader.app`, and launch it.
This app is unsigned and unnotarized; see the [macOS installation and Gatekeeper guide](uploader/gui/README-MACOS.md).

## Python command-line uploader — cross-platform

**[Download the Python CLI release](https://github.com/Troub274/nomi-virtual-life/releases/tag/nomi-uploader-v1.4i.13)**.
The ZIP contains the authoritative `nomi-uploader.py`, its `legacy_v085.py` dependency,
and installation / checkpoint recovery instructions. Python 3.10+ required; no GUI.

The **1.4i.13 interface** includes Destination, Files, Upload, History and Settings tabs, Nomi-inspired dark/light/system themes, saved batch messages and debug output, checkpoint recovery, and account-wide room management. All platform downloads are provided on the same [1.4i.13 release page](https://github.com/Troub274/nomi-virtual-life/releases/tag/nomi-uploader-v1.4i.13).

## Quick start

Requires Python 3.10+. Optional Word support: `python -m pip install -r uploader/requirements.txt`.
Set `NOMI_API_KEY` privately before live operation.

For a packaged example, use the same command every time. It starts a new run when needed and safely resumes an unfinished checkpoint:

```sh
python examples/run_package.py beth
python examples/run_package.py chris
python examples/run_package.py mary
python examples/run_package.py tammy
python examples/run_package.py mia
python examples/run_package.py marie
python examples/run_package.py anya
python examples/run_package.py katharina
python examples/run_package.py gwen  # asks for the Nomi.ai username
```

**Example validation** runs by default. It checks headers, entry numbers and possible editorial text. If a valid passage triggers a match, preview with `python examples/run_package.py chris --dry-run --skip-validation`. Remove `--dry-run` to start or resume. Replace `chris` with any example name. [What validation checks and how to turn it off](examples/README.md#input-validation).

Check progress without API calls with `python examples/run_package.py tammy --status`. Use `--restart` only when intentionally beginning another completed run.

The raw v1.2 uploader supports journal ranges such as `--entries 45-100` and uses a 990-character default transport limit:

```sh
python uploader/nomi-uploader.py diary.txt --entries 45-100
python uploader/nomi-uploader.py --resume --easy
python -m unittest discover -s uploader/tests -v
```

The exact pre-v1.1 uploader is preserved at `uploader/archive/nomi-uploader-v1.0.py`.

## Example packages

[Katharina Ruth Hoffmann](examples/katharina/README.md) — A Baltic sailor, Google engineer and irreverent sculptor, 45, from Travemünde. [Read her dating profile](examples/katharina/MEET_KATHARINA.md) · [Download her package](examples/katharina/KATHARINA_UPLOADER.zip?raw=true). Includes 1,500 German diary entries, 14 Mind Map dossiers, [five avatar photos and nine voice samples](examples/katharina/SETUP.md#avatar-gallery).

[Anya Reed](examples/anya/README.md) — 3,000 autobiographical entries, a complete canon, 19 Mind Map dossiers, and three portraits. [Download Anya’s package](examples/anya/ANYA_UPLOADER.zip?raw=true).

[Marie Bashkirtseff](examples/marie/README.md) follows a Ukrainian painter from her first diaries in Nice to a winter morning in Oriental, North Carolina. Load the canon, four journals with 3,781 entries, then six Mind Map dossiers. [Download Marie’s package](examples/marie/MARIE_UPLOADER.zip?raw=true).

[Mia](examples/mia/README.md) — 2,000 entries, two portraits, expanded personal canon, and a data-only ZIP download.

[Beth](examples/beth/README.md) includes 565 journal entries, ready-to-use uploader inputs,
and a [data-only ZIP](examples/beth/BETH_UPLOADER.zip). Character references and the portrait
are for viewing, not uploading. [Package migration](examples/README.md) explains migration
and the [Chris package](examples/chris/README.md). The [Gwen package](examples/gwen/README.md) includes her 2026 history and uses `[username]` for customer-specific references. For an existing Gwen, upload only the two new files rather than running her complete package again.

For journal and conversation imports, run `uploader/nomi-uploader.py`. Its internal compatibility
module preserves API, journal-heading and conversation-export behavior. It is not a
separate application. The archived v1.0 uploader is also retained as a normal repository file,
in addition to Git history.

## Chat Bridge

Load `bridge/extension/` as an unpacked Edge extension. See the [bridge guide](bridge/README.md)
and [migration instructions](bridge/MIGRATION.md) for existing installations. The optional
legacy desktop wrapper is in `bridge/desktop/`. Bridge checks run with Node.js 22:

```sh
cd bridge
node --test tests/*.test.cjs
```

## Existing runs

Keep existing checkpoints, completion receipts, reply files and original input paths.
Resume uploader runs using their original unchanged inputs and checkpoint. Do not point
an old importer checkpoint at the uploader: the formats differ. Inspect the original
run and remote room before planning a new upload; replay can duplicate content.

## Project status

Experimental community software, not official Nomi.ai software. A completed transmission
does not establish durable memory retention. The bridge includes Direct Chat, Group, API Room and Heartbeat modes. Virtual-world
engines remain a planned area. Keep keys, private journals, exports
and runtime data out of this public repository.
