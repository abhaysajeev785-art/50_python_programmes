def perm(s):
 if len(s)<=1: return [s]
 return [c+p for i,c in enumerate(s) for p in perm(s[:i]+s[i+1:])]
print(*perm(input("Short string: ")),sep="\n")
