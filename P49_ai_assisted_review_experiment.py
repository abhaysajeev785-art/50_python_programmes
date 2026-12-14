"""P49 - AI-assisted review experiment.
Record an independently written solution and review feedback, then run basic tests.
AI suggestions must be checked rather than accepted automatically."""
def main():
    original = input("Paste/describe your independent solution: ").strip()
    feedback = input("Enter AI review feedback: ").strip()
    if not original or not feedback: raise ValueError("Both entries are required.")
    print("\nReview checklist:")
    checks = [
        "Does the suggestion match the question?",
        "Can you explain the suggested change?",
        "Does the code pass normal input tests?",
        "Does it pass boundary and invalid-input tests?",
        "Did you avoid copying unverified changes?"
    ]
    for item in checks: print("[ ]", item)
    with open("ai_review_experiment.txt", "w", encoding="utf-8") as file:
        file.write("INDEPENDENT SOLUTION\n" + original + "\n\nAI FEEDBACK\n" + feedback + "\n")
        file.write("\nVerify every suggestion independently with tests.\n")
    print("Notes saved to ai_review_experiment.txt")
if __name__ == "__main__":
    try: main()
    except (ValueError, OSError) as e: print("Error:", e)