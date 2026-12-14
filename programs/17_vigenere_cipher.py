# Vigenere encryption demo
text=input("Text: "); key=input("Alphabetic key: ").lower(); out=""; j=0
if not key.isalpha():raise SystemExit("Key must contain letters")
for c in text:
 if c.isalpha():
  b=ord('A') if c.isupper() else ord('a')
  out+=chr((ord(c)-b+ord(key[j%len(key)])-97)%26+b); j+=1
 else:out+=c
print(out)
