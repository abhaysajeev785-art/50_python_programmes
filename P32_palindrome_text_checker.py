"""P32 - Palindrome text checker; ignores case, spaces and punctuation."""
def main():
    phrase = input("Enter a phrase: ")
    normalized = "".join(ch.lower() for ch in phrase if ch.isalnum())
    if not normalized: raise ValueError("Enter at least one letter or digit.")
    print("Palindrome" if normalized == normalized[::-1] else "Not a palindrome")
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)