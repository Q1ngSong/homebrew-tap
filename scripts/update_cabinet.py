"""Update the cask only after verifying the official Cabinet release."""
import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen

REPO = "Q1ngSong/Cabinet"
CASK = Path(__file__).resolve().parents[1] / "Casks/cabinet.rb"
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"


def download(url):
    with urlopen(url, timeout=45) as response:
        return response.read()


def updated_cask(source, release):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch("v" + VERSION, tag):
        raise ValueError("Expected a stable vX.Y.Z release")

    (current,) = re.findall(rf'^  version "({VERSION})"$', source, re.MULTILINE)
    (sha,) = re.findall(r'^  sha256 "([0-9a-f]{64})"$', source, re.MULTILINE)
    version = tag[1:]
    if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
        raise ValueError("Refusing to downgrade Cabinet")

    name = f"Cabinet_{version}_arm64.dmg"
    (asset,) = [a for a in release["assets"] if a["name"] == name]
    digest = asset.get("digest") or ""
    if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
        raise ValueError("Missing GitHub SHA-256 digest")
    expected = digest.split(":")[1]
    if version == current:
        if sha != expected:
            raise ValueError("The existing release changed. Review it manually.")
        return source

    base = f"https://github.com/{REPO}/releases/download/{tag}"
    checksums = download(f"{base}/SHA256SUMS").decode().splitlines()
    if f"{expected}  {name}" not in checksums:
        raise ValueError("The release checksums do not match GitHub")
    if hashlib.sha256(download(f"{base}/{name}")).hexdigest() != expected:
        raise ValueError("DMG verification failed")

    return source.replace(f'version "{current}"', f'version "{version}"').replace(sha, expected)


if __name__ == "__main__":
    latest = json.loads(download(f"https://api.github.com/repos/{REPO}/releases/latest"))
    original = CASK.read_text()
    updated = updated_cask(original, latest)
    if updated != original:
        CASK.write_text(updated)
    print("Verified", latest["tag_name"])
