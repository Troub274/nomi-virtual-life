# Nomi Uploader 1.4i.9

- **Destination → Upload to → Private chat** sends file content directly to the selected Nomi’s main chat. The uploader saves returned replies and omits separate opening and reflection messages in this mode.
- The private-chat message budget is 790 characters total, including any framing, for paid Nomi accounts. Preview applies the same limit. Resume uses the checkpoint’s saved plan.
- After `NoReply` or a timeout, the uploader records an unverified delivery if it has no delivery receipt and moves to the next message. Resume skips those recorded positions. The completion report lists unverified deliveries.
- Temporary readiness errors and rate limiting retry within the configured wait period. Documented rejections such as quota exhaustion or an ongoing voice call stop at the unsent message. Unexpected errors with unknown delivery stop for review.
- The CLI exposes the same mode through `--upload-destination private`.

## Downloads

- `NomiUploader-Windows.zip` — Windows GUI plus source CLI.
- `NomiUploader-Linux-x86_64.tar.gz` — Linux GUI plus source CLI.
- `NomiUploader-macOS-arm64.zip` — Apple Silicon macOS GUI plus source CLI.
- `NomiUploader-macOS-x86_64.zip` — Intel macOS GUI plus source CLI.
- `NomiUploader-Python-CLI.zip` — Python-only distribution.

All five packages are part of this release. GUI packages include the Python CLI and its usage instructions. These unsigned builds are installed manually. Pause an active upload and close the app before replacing the executable, then select the saved run and use Normal Resume.
