# Run length encoding
s=input("Text: "); out=[]; i=0
while i<len(s):
 j=i+1
 while j<len(s) and s[j]==s[i]: j+=1
 out.append(s[i]+str(j-i)); i=j
print("".join(out))
