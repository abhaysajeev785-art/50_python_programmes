# Queue menu
from collections import deque
q=deque()
while True:
 c=input("enqueue/dequeue/show/quit: ").lower()
 if c=="enqueue":q.append(input("Value: "))
 elif c=="dequeue":print(q.popleft() if q else "Empty")
 elif c=="show":print(list(q))
 elif c=="quit":break
