# Anagram checker
clean=lambda s: sorted(c.lower() for c in s if c.isalnum())
a=input("First phrase: "); b=input("Second phrase: ")
print("Anagram" if clean(a)==clean(b) else "Not anagram")
