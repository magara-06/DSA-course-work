"""
  Project 4: Contact Management System Develop a contact management application. 
  Each contact should contain:  Name  Phone number  Email  Address 
  The system should support: 
        ADD 
        SEARCH
        UPDATE
        DELETE 
        DISPLAY
        Suggested structure contacts = { "John": { "phone": "0722000000", "email": "john@example.com", "address": "Nakuru" } } 
"""

contacts = { "John": { "phone": "0722000000", "email": "john@example.com", "address": "Nakuru" } }

#function to look up if a contact already exists
def contact_exists():
    name = str(input("Enter the name of the contact: ")).capitalize().strip()
    
    return name in contacts

#function to add contact
def add_contact():
    name = contact_exists()
    
    if name:
        print("Contact already exist in the system")
        return
    else:
        name = str(input("Re-enter the name of the contact for registration: ")).capitalize().strip()
        phone = str(input("Enter the phone number of the contact: ")).strip()
        email = str(input("Enter the email of the contact: ")).strip()
        address = str(input("Enter the address of the contact: ")).strip()
        
        
        
        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }
        
        print(f"Contact {name} added successfully!")
        print(f"Contact details: {contacts}")
    
#function to search for a contact
def search_contact():
    name = contact_exists()
    
    if name:
        print(f"Contact {name} found in the system")
        print(f"Contact details: {contacts[name]}")
    else:
        print("Contact not found in the system")
        
#function to update a contact
def update_contact():
    name = contact_exists()
    
    if name: 
        #if name already exists, prompt user to enter new details for the contact
        phone = str(input("Enter the new phone number of the contact: ")).strip()
        email = str(input("Enter the new email of the contact: ")).strip()
        address = str(input("Enter the new address of the contact: ")).strip()
        
        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }
        
        print(f"Contact {name} updated successfully!")
        print(f"Updated contact details: {contacts[name]}")
    else:
        print("Contact not found in the system")
        
#function to remove a contact
def remove_contact():
    name = contact_exists()
    
    if name:
        
        confirm_name = str(input("confirm the name of contact to remove : ")).strip().capitalize()
        
        del contacts[confirm_name]
        print(f"Contact removed successfully!")
        print(f"Updated contact list: {contacts}")
    else:
        print("Contact not found in the system")
    
#function to display all contacts
def display_contacts():
    if contacts:
        print("Contact list:")
        for name, details in contacts.items():
            print(f"{name}: {details}")
    else:
        print("No contacts found in the system")


while True:
    print("\nContact Management System")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Remove Contact")
    print("5. Display Contacts")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        remove_contact()
    elif choice == "5":
        display_contacts()
    elif choice == "6":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")