import json
from urllib.request import urlopen
try:
 with urlopen(input("JSON API URL: "),timeout=8) as r: data=json.loads(r.read())
 print(json.dumps(data,indent=2))
except Exception as e: print("Request failed:",e)
