# Singly linked list
class Node:
 def __init__(self,v):self.value=v;self.next=None
head=None; tail=None
for v in input("Values: ").split():
 n=Node(v)
 if tail:tail.next=n
 else:head=n
 tail=n
while head:print(head.value,end=" -> ");head=head.next
print("None")
