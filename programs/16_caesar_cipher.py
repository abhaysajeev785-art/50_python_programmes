# Caesar cipher
s=input("Text: "); shift=int(input("Shift: ")); out=""
for c in s:
 if c.isalpha():
  base=ord('A') if c.isupper() else ord('a')
  c=chr((ord(c)-base+shift)%26+base)
 out+=c
print(out)
