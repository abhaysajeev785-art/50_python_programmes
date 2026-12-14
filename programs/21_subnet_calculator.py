import ipaddress
try:
 n=ipaddress.ip_interface(input("IPv4/CIDR: ")).network
 print("Network:",n.network_address,"Broadcast:",n.broadcast_address,"Mask:",n.netmask,"Addresses:",n.num_addresses)
except ValueError as e: print("Invalid:",e)
