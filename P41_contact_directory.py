"""P41 - Contact directory using a dictionary"""
def main():
    contacts = {}
    while True:
        print("\n1 Add  2 Search  3 Update  4 Remove  5 Display  0 Exit")
        choice = input("Choice: ")
        if choice == "1":
            name, phone = input("Name: ").strip(), input("Phone: ").strip()
            if not name or not phone: print("Name and phone are required.")
            else: contacts[name] = phone; print("Contact saved.")
        elif choice == "2":
            name = input("Name to search: ").strip()
            print(contacts.get(name, "Contact not found."))
        elif choice == "3":
            name = input("Name to update: ").strip()
            if name in contacts: contacts[name] = input("New phone: ").strip(); print("Updated.")
            else: print("Contact not found.")
        elif choice == "4":
            name = input("Name to remove: ").strip()
            print("Removed." if contacts.pop(name, None) is not None else "Contact not found.")
        elif choice == "5":
            for name, phone in sorted(contacts.items()): print(name, ":", phone)
        elif choice == "0": break
        else: print("Choose a valid menu option.")
if __name__ == "__main__":
    main()