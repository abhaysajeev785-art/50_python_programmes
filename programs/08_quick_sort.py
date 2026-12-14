# Quick sort
def quick(a):
 if len(a)<2:return a
 p=a[len(a)//2]
 return quick([x for x in a if x<p])+[x for x in a if x==p]+quick([x for x in a if x>p])
print(quick(list(map(int,input("Numbers: ").split()))))
