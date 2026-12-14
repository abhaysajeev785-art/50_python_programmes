# File integrity verification
import hashlib
path=input("File: "); expected=input("Trusted SHA256: ").strip().lower(); h=hashlib.sha256()
with open(path,"rb") as f:
 for block in iter(lambda:f.read(65536),b""):h.update(block)
print("MATCH" if h.hexdigest()==expected else "MISMATCH")
