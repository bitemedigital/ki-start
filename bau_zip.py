#!/usr/bin/env python3
"""Baut das Startpaket reproduzierbar, mit UTF-8 und NFC-Dateinamen."""
import hashlib
import json
import unicodedata
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT / "PAKET"
VERSION = "1.1"


def build():
    for name in ("LICENSE", "QUELLEN.md", "CHANGELOG.md"):
        content = (ROOT / name).read_bytes()
        target = PACKAGE / name
        if target.exists():
            target.read_bytes()
        target.write_bytes(content)
    files = []
    seen = set()
    for source in sorted(PACKAGE.rglob("*")):
        if source.is_symlink():
            raise ValueError("Verknüpfungen gehören nicht ins Paket.")
        if not source.is_file():
            continue
        relative = source.relative_to(PACKAGE)
        if any(part.startswith(".") or part == "__pycache__" for part in relative.parts):
            continue
        name = unicodedata.normalize("NFC", relative.as_posix())
        if name.casefold() in seen:
            raise ValueError("Dateinamen sind auf Windows nicht eindeutig.")
        seen.add(name.casefold())
        content = source.read_bytes()
        content.decode("utf-8")
        files.append((name, content))
    if not files:
        raise ValueError("Das Paket ist leer.")
    destination = ROOT / "dist"
    destination.mkdir(exist_ok=True)
    archive = destination / "KI-Start-Talents.zip"
    if archive.exists():
        archive.read_bytes()
    with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as output:
        for name, content in sorted(files):
            entry = ZipInfo("KI-Start-Talents/" + name, date_time=(2026, 11, 27, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            output.writestr(entry, content)
    payload = archive.read_bytes()
    public_archive = ROOT / "docs" / archive.name
    public_archive.parent.mkdir(exist_ok=True)
    if public_archive.exists():
        public_archive.read_bytes()
    public_archive.write_bytes(payload)
    manifest = {
        "version": VERSION,
        "archive": archive.name,
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "files": [{"path": name, "sha256": hashlib.sha256(content).hexdigest()}
                  for name, content in sorted(files)],
    }
    (destination / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (destination / "SHA256SUMS.txt").write_text(manifest["sha256"] + "  " + archive.name + "\n", encoding="utf-8")
    page = ROOT / "docs" / "index.html"
    import re
    original = page.read_text(encoding="utf-8")
    updated, count = re.subn(r"ZIP, [0-9]+ KB", f"ZIP, {(len(payload) + 1023) // 1024} KB", original)
    if count != 1:
        raise ValueError("Download-Größe auf der Seite nicht eindeutig gefunden.")
    page.write_text(updated, encoding="utf-8")
    print(f"Version {VERSION}: {len(files)} Dateien, {len(payload)} Bytes, SHA-256 {manifest['sha256']}")


if __name__ == "__main__":
    build()
