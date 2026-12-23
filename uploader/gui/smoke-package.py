"""Start the actual executable from the final release archive in clean app data."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile


def main():
    platform, archive_name, version = sys.argv[1:]
    archive = Path(archive_name).resolve()
    with tempfile.TemporaryDirectory(prefix="uploader-smoke-") as directory:
        root = Path(directory)
        extracted = root / "extracted"
        extracted.mkdir()
        if platform == "linux":
            subprocess.run(["tar", "-xzf", str(archive), "-C", str(extracted)], check=True)
            exe = extracted / "NomiUploader"
        elif platform == "windows":
            with zipfile.ZipFile(archive) as package:
                package.extractall(extracted)
            exe = extracted / "NomiUploader.exe"
        elif platform in ("macos-arm64", "macos-x86_64"):
            # Preserve the app bundle's permissions and symlinks.
            subprocess.run(["ditto", "-x", "-k", str(archive), str(extracted)], check=True)
            exe = extracted / "macos-package/NomiUploader.app/Contents/MacOS/NomiUploader"
        else:
            raise ValueError(f"Unknown GUI platform: {platform}")
        if not exe.is_file():
            raise FileNotFoundError(exe)
        marker = root / "startup-ok.txt"
        env = os.environ.copy()
        for name in ("PYTHONHOME", "PYTHONPATH", "LD_LIBRARY_PATH", "NOMI_API_KEY"):
            env.pop(name, None)
        env["LOCALAPPDATA"] = str(root / "appdata")
        subprocess.run([str(exe), "--startup-check", str(marker)],
                       cwd=extracted, env=env, timeout=180, check=True)
        if not marker.is_file() or marker.read_text(encoding="utf-8") != version:
            raise RuntimeError("Packaged executable did not confirm initialization")
        print(f"{platform}: packaged GUI {version} initialized successfully")


if __name__ == "__main__":
    main()
