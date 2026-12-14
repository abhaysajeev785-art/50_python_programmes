"""P50 - Final portfolio validation and index generator"""
from pathlib import Path
import json
def main():
    root = Path(".")
    programs = sorted(root.glob("P[0-9][0-9]_*.py"))
    if not programs: raise FileNotFoundError("No P01-P50 Python files found in this folder.")
    results = []
    for path in programs:
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
            status = "PASS - syntax valid"
        except (SyntaxError, OSError) as error:
            status = f"FAIL - {error}"
        results.append({"file": path.name, "result": status})
    with open("portfolio_index.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)
    for item in results: print(item["file"], ":", item["result"])
    passed = sum(item["result"].startswith("PASS") for item in results)
    print(f"\nValidated {len(results)} files: {passed} passed, {len(results)-passed} failed.")
    print("Index saved to portfolio_index.json.")
    print("Reflection: Syntax checks are only a first step; run normal, boundary and invalid tests too.")
if __name__ == "__main__":
    try: main()
    except OSError as e: print("File error:", e)