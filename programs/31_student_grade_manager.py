students={}
while True:
 name=input("Name (blank ends): ")
 if not name: break
 students[name]=float(input("Mark /100: "))
for name,mark in students.items(): print(name,mark,"A" if mark>=80 else "B" if mark>=60 else "C" if mark>=40 else "F")
if students: print("Average:",sum(students.values())/len(students))
