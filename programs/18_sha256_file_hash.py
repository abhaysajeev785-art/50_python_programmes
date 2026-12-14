# SHA-256 file hash
import hashlib
path=input("File: "); h=hashlib.sha256()
with open(path,"rb") as f:
 for chunk in iter(lambda:f.read(65536),b""):h.update(chunk)
print(h.hexdigest())
