import socket
host=input("Host you own or are authorized to test: ")
for p in map(int,input("Ports, comma-separated: ").split(",")):
 with socket.socket() as s:
  s.settimeout(1); result=s.connect_ex((host,p))
 print(p,"OPEN" if result==0 else "closed/filtered")
