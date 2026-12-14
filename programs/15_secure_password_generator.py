# Secure random password generator
import secrets,string
n=int(input("Length (12+): "))
if n<12:raise SystemExit("Use at least 12 characters")
chars=string.ascii_letters+string.digits+string.punctuation
print("".join(secrets.choice(chars) for _ in range(n)))
