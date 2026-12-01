from pathlib import Path
from zipfile import ZipFile
import os
import tempfile

jar_path = Path("openaudible.jar")
entriesToRemove = [
    "META-INF/MANIFEST.MF",
    "META-INF/X_509_CE.EC",
    "META-INF/X_509_CE.SF"
    ]

fd, temp_name = tempfile.mkstemp(dir=jar_path.parent, suffix=".jar")
os.close(fd)
found = False

try:
    with ZipFile(jar_path, "r") as source, ZipFile(temp_name, "w") as target:
        target.comment = source.comment
        for info in source.infolist():
            if info.filename in entriesToRemove:
                found = True
                continue
            with source.open(info) as file:
                target.writestr(info, file.read())

    if not found:
        raise FileNotFoundError(f"Entry not found: {', '.join(entriesToRemove)}")

    os.replace(temp_name, jar_path)
finally:
    if os.path.exists(temp_name):
        os.remove(temp_name)