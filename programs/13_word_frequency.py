# Word frequency
from collections import Counter
import re
words=re.findall(r"\b\w+\b",input("Text: ").lower())
for word,count in Counter(words).most_common():print(word,count)
