from pathlib import Path
p=Path(input("File: ")); h=p.read_bytes()[:8]
signatures={b"\x89PNG\r\n\x1a\n":"PNG",b"\xff\xd8\xff":"JPEG",b"GIF87a":"GIF",b"GIF89a":"GIF",b"%PDF-":"PDF"}
print(next((name for sig,name in signatures.items() if h.startswith(sig)),"Unknown"))
