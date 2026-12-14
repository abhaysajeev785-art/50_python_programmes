# Binary search
a=sorted(map(int,input("Sorted values: ").split())); target=int(input("Target: "))
lo,hi=0,len(a)-1; found=-1
while lo<=hi:
 m=(lo+hi)//2
 if a[m]==target: found=m; break
 if a[m]<target: lo=m+1
 else: hi=m-1
print("Index:",found)
