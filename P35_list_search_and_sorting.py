"""P35 - Linear search and selection sort; compare with built-ins."""
def selection_sort(items):
    data = items.copy()
    for i in range(len(data)):
        smallest = i
        for j in range(i + 1, len(data)):
            if data[j] < data[smallest]: smallest = j
        data[i], data[smallest] = data[smallest], data[i]
    return data
def linear_search(items, target):
    for index, value in enumerate(items):
        if value == target: return index
    return -1
def main():
    values = [int(x) for x in input("Enter integers separated by spaces: ").split()]
    if not values: raise ValueError("List cannot be empty.")
    target = int(input("Value to search: "))
    print("Linear search index:", linear_search(values, target))
    print("Selection sort:", selection_sort(values))
    print("Built-in sorted:", sorted(values))
if __name__ == "__main__":
    try: main()
    except ValueError as e: print("Invalid input:", e)