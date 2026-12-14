import xml.etree.ElementTree as ET
try:
 root=ET.parse(input("XML file: ")).getroot()
 print("Root:",root.tag)
 for e in root.iter(): print(e.tag,e.attrib,(e.text or "").strip())
except (ET.ParseError,OSError) as e: print("XML error:",e)
