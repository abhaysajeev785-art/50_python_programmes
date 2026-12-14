# Stack menu
s=[]
while True:
 c=input("push/pop/show/quit: ").lower()
 if c=="push":s.append(input("Value: "))
 elif c=="pop":print(s.pop() if s else "Empty")
 elif c=="show":print(s[::-1])
 elif c=="quit":break
