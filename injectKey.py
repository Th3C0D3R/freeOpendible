import zipfile
import os
import argparse
from pathlib import Path


parser = argparse.ArgumentParser(
    description="Replace a file inside a JAR archive."
)

parser.add_argument("jar", help="Path to the JAR file")
parser.add_argument("target", help="File path inside the JAR")
parser.add_argument("replacement", help="Path to the replacement file")

args = parser.parse_args()

jar_path = Path(args.jar)
replacement_path = Path(args.replacement)
internal_path = args.target.replace("\\", "/")
temp_path = Path(str(jar_path) + ".tmp")

# Read replacement file
replacement = replacement_path.read_bytes()
found = False

try:
    with zipfile.ZipFile(jar_path, "r") as source:
        with zipfile.ZipFile(temp_path, "w") as target:

            target.comment = source.comment

            for entry in source.infolist():

                if entry.filename == internal_path:
                    # Write replacement file
                    target.writestr(entry, replacement)
                    found = True
                else:
                    # Preserve existing file
                    target.writestr(entry, source.read(entry))

    if not found:
        raise FileNotFoundError(
            f"Target not found inside JAR: {internal_path}"
        )

    # Overwrite original JAR
    os.replace(temp_path, jar_path)

    print(f"Successfully replaced: {internal_path}")

finally:
    # Clean up temporary file if something failed
    temp_path.unlink(missing_ok=True)