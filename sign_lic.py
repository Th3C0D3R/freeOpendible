import base64
import json
import sys
from pathlib import Path
import secrets
import string
import zlib


from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

CHARSET = string.ascii_uppercase + string.digits

def signing_bytes(data: dict) -> bytes:
    return json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def java_hashcode(text):
    # Replicate Java's String.hashCode() with 32-bit overflow
    h = 0
    for c in text:
        h = (31 * h + ord(c)) & 0xFFFFFFFF

    return h

def generate_checksum(data):
    # Equivalent to Java's Integer.toHexString(hash).toUpperCase()
    hex_hash = format(java_hashcode(data), "X")

    # Return the first two hexadecimal characters
    return hex_hash[:2]

def generate_license():
    while True:
        # Generate 10 random alphanumeric characters
        data = "".join(secrets.choice(CHARSET) for _ in range(10))

        # Calculate the checksum
        checksum = generate_checksum(data)

        if len(checksum) == 2:
            break

    # Append checksum and format as XXXX-XXXX-XXYY
    key = data + checksum

    return f"{key[:4]}-{key[4:8]}-{key[8:]}"

def validate_license(key):
    key = key.replace("-", "").upper()

    if len(key) != 12 or any(c not in CHARSET for c in key):
        return False

    return key[10:] == generate_checksum(key[:10])

def get_payload(data):
    return "".join(
        data[k] if isinstance(data[k], str)
        else json.dumps(data[k], separators=(",", ":"), ensure_ascii=False)
        for k in sorted(data)
    ).encode("utf-8")


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit(
            "Usage: python sign_license.py PRIVATE_KEY.der PAYLOAD.json LICENSE.json"
        )

    key_path, payload_path, output_path = map(Path, sys.argv[1:])
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit("The payload must be a JSON object.")

    key = serialization.load_der_private_key(key_path.read_bytes(), password=None)
    if not isinstance(key, rsa.RSAPrivateKey):
        raise SystemExit("The signing key must be an RSA private key.")

    license_key = generate_license()

    print(license_key)
    print(validate_license(license_key))
    
    payload["license"] = license_key

    signature = key.sign(
        get_payload(payload),
        padding.PKCS1v15(),
        hashes.SHA1(),
    )
    license_document = {
        "license_data": payload,
        "license_hash": base64.b64encode(signature).decode("ascii"),
    }
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(license_document, file, indent=2, ensure_ascii=False)
        file.write("\n")


if __name__ == "__main__":
    main()