from functools import lru_cache
@lru_cache(None)
def fib(n): return n if n<2 else fib(n-1)+fib(n-2)
count=int(input("Terms: "))
print([fib(i) for i in range(count)])
