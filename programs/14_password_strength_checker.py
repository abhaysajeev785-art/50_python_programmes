# Password strength checker
import string
p=input("Password: ")
tests=[len(p)>=12,any(c.islower() for c in p),any(c.isupper() for c in p),any(c.isdigit() for c in p),any(c in string.punctuation for c in p)]
print("Checks passed:",sum(tests),"/ 5")
