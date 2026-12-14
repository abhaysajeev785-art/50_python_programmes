# Install dependency: pip install cryptography
from pathlib import Path
from cryptography.fernet import Fernet
keyfile=Path("vault.key")
if not keyfile.exists(): keyfile.write_bytes(Fernet.generate_key())
vault=Fernet(keyfile.read_bytes()); secret=input("Secret to encrypt: ").encode()
encrypted=vault.encrypt(secret); Path("secret.enc").write_bytes(encrypted)
print("Encrypted file saved; verification:",vault.decrypt(encrypted).decode())
