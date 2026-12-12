# Nomi Uploader 1.4i.8

- History loads saved messages and debug output by pass and batch. **Go to checkpoint** selects the relevant position. Copy its `PASS:MESSAGE` value or preview the selected message before a manual restart.
- A saved run exposes **Resume**, **Restart**, **Modify**, **Resume in a new room**, and **Delete Run**. Delete Run moves completed or unfinished run files to the local `deleted-runs` folder.
- A paused run can continue in a fresh room from its checkpoint. **Destination → Manage all account rooms** includes rooms whose Nomi was deleted. Room deletion warns about unfinished runs and offers an explicit override.
- New uploads validate the queue before sending and apply the same export prompt and interval settings as Preview. Blank file intervals inherit Settings and zero disables repetition or replies.
- Recovery stays tied to the selected run and checkpoint generation. A newer reply attempt requires its own result, and a fully confirmed run can finish saving its local output after interruption.
- **Reply received — Continue** acknowledges a late private-chat reply and continues from the checkpoint without authorizing a retry. Advanced recovery accepts valid pass and message positions such as `1:499`.
- The uploader guide documents the Knowledge-mode workaround for undated or inconsistently formatted transcripts.
- The Recommended Action box updates only when its text changes. The workspace and history load even if API-key setup is canceled.

## Downloads

- `NomiUploader-Windows.zip` — Windows GUI plus source CLI.
- `NomiUploader-Linux-x86_64.tar.gz` — Linux GUI plus source CLI.
- `NomiUploader-macOS-arm64.zip` — Apple Silicon macOS GUI plus source CLI.
- `NomiUploader-macOS-x86_64.zip` — Intel macOS GUI plus source CLI.
- `NomiUploader-Python-CLI.zip` — Python-only distribution.

All five packages are part of this release. GUI packages include the Python CLI and its usage instructions. These unsigned builds are installed manually. Pause an active upload and close the app before replacing the executable, then select the saved run and use Normal Resume.
