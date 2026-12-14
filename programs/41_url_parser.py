from urllib.parse import urlparse,parse_qs
u=urlparse(input("URL: "))
print("Scheme:",u.scheme,"Host:",u.hostname,"Port:",u.port,"Path:",u.path,"Query:",parse_qs(u.query))
