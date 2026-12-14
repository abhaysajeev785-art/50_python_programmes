# Sieve of Eratosthenes
n=int(input("Limit: "))
prime=[True]*(n+1)
if n>=0: prime[0]=False
if n>=1: prime[1]=False
for p in range(2,int(n**0.5)+1):
    if prime[p]:
        for k in range(p*p,n+1,p): prime[k]=False
print([i for i,v in enumerate(prime) if v])
