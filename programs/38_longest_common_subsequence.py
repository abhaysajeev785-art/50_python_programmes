a=input("First: "); b=input("Second: "); d=[[""]*(len(b)+1) for _ in range(len(a)+1)]
for i in range(1,len(a)+1):
 for j in range(1,len(b)+1):
  d[i][j]=d[i-1][j-1]+a[i-1] if a[i-1]==b[j-1] else max(d[i-1][j],d[i][j-1],key=len)
print("LCS:",d[-1][-1],"Length:",len(d[-1][-1]))
