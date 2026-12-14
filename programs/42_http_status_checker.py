from urllib.request import Request,urlopen
from urllib.error import URLError,HTTPError
url=input("HTTP/HTTPS URL: ")
try:
 with urlopen(Request(url,method="HEAD"),timeout=5) as r: print("Status:",r.status)
except (URLError,HTTPError,ValueError) as e: print("Request failed:",e)
