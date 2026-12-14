expenses={}
while True:
 category=input("Category (blank ends): ")
 if not category: break
 amount=float(input("Amount: ")); expenses[category]=expenses.get(category,0)+amount
for k,v in expenses.items(): print(k,round(v,2))
print("Total:",sum(expenses.values()))
