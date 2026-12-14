# Merge sort
def sort(a):
 if len(a)<2:return a
 m=len(a)//2; x=sort(a[:m]); y=sort(a[m:]); r=[]
 while x and y:r.append(x.pop(0) if x[0]<=y[0] else y.pop(0))
 return r+x+y
print(sort(list(map(int,input("Numbers: ").split()))))
