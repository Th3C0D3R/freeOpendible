from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

private_path = Path("signing-private.der")
public_path = Path("signing-public.der")

if private_path.exists() or public_path.exists():
    raise SystemExit("A key file already exists. Use a fresh directory.")

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=3072,
)

private_der = private_key.private_bytes(
    encoding=serialization.Encoding.DER,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption(),
)
public_der = private_key.public_key().public_bytes(
    encoding=serialization.Encoding.DER,
    format=serialization.PublicFormat.SubjectPublicKeyInfo,
)

with private_path.open("xb") as file:
    file.write(private_der)

with public_path.open("xb") as file:
    file.write(public_der)