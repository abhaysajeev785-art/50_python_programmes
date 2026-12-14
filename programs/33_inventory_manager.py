stock={}
while True:
 action=input("set/remove/show/quit: ").lower()
 if action=="set": stock[input("Item: ")]=int(input("Quantity: "))
 elif action=="remove": stock.pop(input("Item: "),None)
 elif action=="show": print(stock)
 elif action=="quit": break
