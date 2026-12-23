# Nomi Uploader 1.4i.13

- Fixed the Linux executable packaging regression by isolating the Ubuntu system Python build from the test runner Python. Each GUI package must now initialize successfully from its extracted release archive before publishing.
- Private-chat reflection replies during room uploads now automatically resume after HTTP 5xx errors, up to three additional attempts per reflection. A successful reply resets the retry budget; three failed resumes stop for review.
- Enabled by default. Disable **Destination → Auto-resume private replies on HTTP 5xx** or pass `--no-auto-resume-private-5xx` on the CLI. A retry may duplicate the private reflection prompt, but confirmed room content is never resent.
- Pause, room replies, direct private-content uploads, message limits, saved chunk boundaries and checkpoint format are unchanged from 1.4i.11. AI Bridge 1.0.45 is bundled unchanged.

## Downloads

- `AI-Bridge-1.0.45.zip` — unpacked browser extension, with installation and CLI guides.
- `NomiUploader-Windows.zip` — Windows GUI plus source CLI.
- `NomiUploader-Linux-x86_64.tar.gz` — Linux GUI plus source CLI.
- `NomiUploader-macOS-arm64.zip` — Apple Silicon macOS GUI plus source CLI.
- `NomiUploader-macOS-x86_64.zip` — Intel macOS GUI plus source CLI.
- `NomiUploader-Python-CLI.zip` — Python-only distribution.

Platform packages are published independently after their own tests and builds pass. If an asset is missing, that platform has not completed yet; check the release workflow for its status. Previously published platform packages remain available on their original releases. GUI packages include the Python CLI and its usage instructions. These unsigned builds are installed manually. Pause an active upload and close the app before replacing the executable, then select the saved run and use Normal Resume.
