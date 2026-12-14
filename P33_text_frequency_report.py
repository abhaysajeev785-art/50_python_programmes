"""P33 - Text frequency report"""
from collections import Counter
def main():
    sentence = input("Enter a sentence: ")
    if not sentence.strip(): raise ValueError("Sentence cannot be empty.")
    vowels = sum(ch.lower() in "aeiou" for ch in sentence)
    words = sentence.split()
    frequencies = Counter(ch.lower() for ch in sentence if not ch.isspace())
    print("Vowels:", vowels)
    print("Word count:", len(words))
    print("Character frequency:")
    for char, count in sorted(frequencies.items()):
        print(f"{char!r}: {count}")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)