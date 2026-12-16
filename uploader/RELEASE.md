# Nomi Uploader 1.4i.10

- **History → Restart by date and time** finds the first dated export message at or after the selected time. Choose local time or UTC and preview the sender, timestamp, message number and first chunk before restarting.
- For a revised export, choose **Modify** and then **Restart modified run by date**. The uploader checks the preview before changing the checkpoint.
- The CLI accepts `--resume --manual-restart 1:@2025-05-01T00:00:00Z`. Numeric restarts remain available.

## Downloads

- `NomiUploader-Windows.zip` — Windows GUI plus source CLI.
- `NomiUploader-Linux-x86_64.tar.gz` — Linux GUI plus source CLI.
- `NomiUploader-macOS-arm64.zip` — Apple Silicon macOS GUI plus source CLI.
- `NomiUploader-macOS-x86_64.zip` — Intel macOS GUI plus source CLI.
- `NomiUploader-Python-CLI.zip` — Python-only distribution.

All five packages are part of this release. GUI packages include the Python CLI and its usage instructions. These unsigned builds are installed manually. Pause an active upload and close the app before replacing the executable, then select the saved run and use Normal Resume.
