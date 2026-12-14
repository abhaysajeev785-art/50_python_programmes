books={"Python":True,"Networking":True,"Cybersecurity":True}
while True:
 action=input("borrow/return/list/quit: ").lower()
 if action=="quit": break
 if action=="list": print({k:("available" if v else "borrowed") for k,v in books.items()})
 elif action in ("borrow","return"):
  name=input("Book: ")
  if name in books: books[name]=(action=="return")
  else: print("Unknown book")
