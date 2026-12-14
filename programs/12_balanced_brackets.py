# Balanced brackets
s=input("Expression: "); stack=[]; pairs={')':'(',']':'[','}':'{'}; ok=True
for c in s:
 if c in "([{":stack.append(c)
 elif c in pairs:
  if not stack or stack.pop()!=pairs[c]:ok=False;break
print("Balanced" if ok and not stack else "Not balanced")
