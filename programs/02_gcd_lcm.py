# GCD and LCM
import math
a,b=map(int,input("Two integers: ").split())
g=math.gcd(a,b)
print("GCD:",g,"LCM:",abs(a*b)//g if g else 0)
