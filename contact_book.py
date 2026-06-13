import json
import os
import re

# File path to store contacts
CONTACTS_FILE = "contacts.json"

def load_contacts():
    """Loads contacts from the JSON file. Returns an empty dictionary if file not found."""
    if not os.path.exists(CONTACTS_FILE):
        return {}
    try:
        with open(CONTACTS_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print("\n[!] Warning: Could not read contacts.json. Starting with a clean book.")
        return {}

def save_contacts(contacts):
    """Saves the contacts dictionary to the JSON file."""
    try:
        with open(CONTACTS_FILE, "w") as file:
            json.dump(contacts, file, indent=4)
    except IOError:
        print("\n[!] Error: Could not save contacts to file.")

def display_header(title):
    """Prints a styled header for the console menu."""
    print("\n" + "=" * 50)
    print(f"{title:^50}")
    print("=" * 50)

def get_valid_phone():
    """Prompts user for a phone number and validates it."""
    while True:
        phone = input("Enter Phone Number: ").strip()
        # Basic validation: check if it contains at least 3 digits and only valid characters (+, -, space, digits)
        if re.match(r"^\+?[0-9\-\s]{3,20}$", phone):
            return phone
        else:
            print("[!] Invalid phone number format. Please try again (e.g., +1-555-0199 or 0987654321).")

def add_contact(contacts):
    """Adds a new contact to the dictionary."""
    display_header("ADD NEW CONTACT")
    name = input("Enter Contact Name: ").strip()
    if not name:
        print("[!] Contact name cannot be empty.")
        return
    
    # Check if contact already exists
    # We do a case-insensitive check to avoid duplicate confusion, but store as entered
    existing_key = None
    for key in contacts:
        if key.lower() == name.lower():
            existing_key = key
            break
            
    if existing_key:
        print(f"[!] Contact '{existing_key}' already exists with number: {contacts[existing_key]}")
        overwrite = input("Do you want to overwrite this contact? (y/n): ").strip().lower()
        if overwrite != 'y':
            print("Action cancelled.")
            return

    phone = get_valid_phone()
    contacts[name] = phone
    save_contacts(contacts)
    print(f"\n[+] Contact '{name}' successfully saved!")

def view_all_contacts(contacts):
    """Displays all contacts sorted alphabetically by name."""
    display_header("ALL CONTACTS")
    if not contacts:
        print(f"{'No contacts found. Your contact book is empty.':^50}")
        print("=" * 50)
        return

    # Print table header
    print(f"{'Name':<25} | {'Phone Number':<20}")
    print("-" * 50)
    for name in sorted(contacts.keys(), key=lambda s: s.lower()):
        print(f"{name:<25} | {contacts[name]:<20}")
    print("=" * 50)
    print(f"Total Contacts: {len(contacts)}")

def search_contact(contacts):
    """Searches for a contact by name (case-insensitive substring match)."""
    display_header("SEARCH CONTACT")
    search_query = input("Enter name to search: ").strip().lower()
    if not search_query:
        print("[!] Search query cannot be empty.")
        return

    results = {name: phone for name, phone in contacts.items() if search_query in name.lower()}

    if not results:
        print(f"\nNo contacts matching '{search_query}' were found.")
        return

    print(f"\nFound {len(results)} matching contact(s):")
    print(f"\n{'Name':<25} | {'Phone Number':<20}")
    print("-" * 50)
    for name, phone in sorted(results.items(), key=lambda x: x[0].lower()):
        print(f"{name:<25} | {phone:<20}")
    print("=" * 50)

def delete_contact(contacts):
    """Deletes a contact from the dictionary."""
    display_header("DELETE CONTACT")
    name_to_delete = input("Enter the exact name of the contact to delete: ").strip()
    if not name_to_delete:
        print("[!] Name cannot be empty.")
        return

    # Find the exact key case-insensitively
    target_key = None
    for key in contacts:
        if key.lower() == name_to_delete.lower():
            target_key = key
            break

    if target_key:
        confirm = input(f"Are you sure you want to delete '{target_key}'? (y/n): ").strip().lower()
        if confirm == 'y':
            del contacts[target_key]
            save_contacts(contacts)
            print(f"\n[-] Contact '{target_key}' deleted successfully.")
        else:
            print("Deletion cancelled.")
    else:
        print(f"\n[!] Contact '{name_to_delete}' not found in your book.")

def main():
    contacts = load_contacts()
    
    while True:
        display_header("CONTACT BOOK")
        print("1. Add New Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")
        print("=" * 50)
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            view_all_contacts(contacts)
        elif choice == '3':
            search_contact(contacts)
        elif choice == '4':
            delete_contact(contacts)
        elif choice == '5':
            print("\nThank you for using Contact Book. Goodbye!\n")
            break
        else:
            print("\n[!] Invalid choice. Please enter a number between 1 and 5.")
        
        # Pause for user readability before clearing/continuing
        input("\nPress Enter to return to main menu...")

if __name__ == "__main__":
    main()