# Nomi Uploader 1.4i.11

- New room and private-chat uploads default to a 990-character message budget, including framing. The configured API ceiling is 1,000 characters. Existing checkpoints retain their original plans and limits.
- AI Bridge 1.0.45 uses the current Direct CLI from the development branch, with a 990-character budget across Direct, Group and API Room modes. Queue framing fits within that budget.
- Preview, uploader CLI, desktop builds, and the Bridge extension use the updated limits.

## Downloads

- `AI-Bridge-1.0.45.zip` — updated unpacked browser extension, with installation and CLI guides.
- `NomiUploader-Windows.zip` — Windows GUI plus source CLI.
- `NomiUploader-Linux-x86_64.tar.gz` — Linux GUI plus source CLI.
- `NomiUploader-macOS-arm64.zip` — Apple Silicon macOS GUI plus source CLI.
- `NomiUploader-macOS-x86_64.zip` — Intel macOS GUI plus source CLI.
- `NomiUploader-Python-CLI.zip` — Python-only distribution.

The five uploader packages are part of this release. GUI packages include the Python CLI and its usage instructions. These unsigned builds are installed manually. Pause an active upload and close the app before replacing the executable, then select the saved run and use Normal Resume.
