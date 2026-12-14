# IPv4 validator
ip=input("IPv4: "); parts=ip.split(".")
valid=len(parts)==4 and all(p.isdigit() and (p=="0" or not p.startswith("0")) and 0<=int(p)<=255 for p in parts)
print("Valid" if valid else "Invalid")
