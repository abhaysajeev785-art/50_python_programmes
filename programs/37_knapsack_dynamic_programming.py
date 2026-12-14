w=list(map(int,input("Weights: ").split())); v=list(map(int,input("Values: ").split())); cap=int(input("Capacity: "))
if len(w)!=len(v): raise SystemExit("Lists must have equal length")
dp=[0]*(cap+1)
for weight,value in zip(w,v):
 for c in range(cap,weight-1,-1): dp[c]=max(dp[c],dp[c-weight]+value)
print("Maximum value:",dp[cap])
