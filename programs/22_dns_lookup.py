import socket
host=input("Hostname: ")
try:
 for ip in sorted({x[4][0] for x in socket.getaddrinfo(host,None)}): print(ip)
except socket.gaierror as e: print("Lookup failed:",e)
