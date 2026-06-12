import json
import os

FILENAME = "contacts.json"

def load_contacts():
    if not os.path.exists(FILENAME): return {}
    with open(FILENAME, "r") as f:
        try: return json.load(f)
        except json.JSONDecodeError: return {}

def save_contacts(contacts):
    with open(FILENAME, "w") as f: json.dump(contacts, f, indent=4)

def add_contacts(contacts):
    name = input("Enter name: ").strip()
    if not name: return
    contacts[name] = {"phone": input("Phone: "), "email": input("Email: ")}
    save_contacts(contacts)
    print(f"'{name}' added.")

def view_contacts(contacts):
    if not contacts: print("Empty."); return
    for name, info in contacts.items():
        print(f"{name}: {info['phone']}, {info['email']}")

def main():
    contacts = load_contacts()
    while True:
        print("\n1.Add 2.View 3.Exit")
        choice = input("Choice: ")
        if choice == "1": add_contacts(contacts)
        elif choice == "2": view_contacts(contacts)
        elif choice == "3": break

if __name__ == "__main__": main()