"""P47 - Clean a text file by removing blank lines and normalizing whitespace"""
def main():
    source = input("Input text file: ").strip()
    destination = input("Output file [cleaned.txt]: ").strip() or "cleaned.txt"
    cleaned = []
    with open(source, encoding="utf-8") as file:
        for line in file:
            normalized = " ".join(line.split())
            if normalized: cleaned.append(normalized)
    with open(destination, "w", encoding="utf-8") as file:
        file.write("\n".join(cleaned) + ("\n" if cleaned else ""))
    print(f"Saved {len(cleaned)} cleaned lines to {destination}.")
if __name__ == "__main__":
    try: main()
    except OSError as e: print("File error:", e)