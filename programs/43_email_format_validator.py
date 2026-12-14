import re
email=input("Email: ").strip()
print("Valid format" if re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",email) else "Invalid format")
