class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

class ContactManager:
    def _init_(self):
        self.contacts = []
        self.load_contacts()
    
    def load_contacts(self):
        try:
            with open('contacts.txt', 'r') as file:
                for line in file:
                    name, phone = line.strip().split(',')
                    contact = Contact(name, phone)
                    self.contacts.append(contact)
            print("Contacts loaded successfully.")
        except FileNotFoundError:
            print("No existing contacts file found. Starting fresh.")
    
    def save_contacts(self):
        with open('contacts.txt', 'w') as file:
            for contact in self.contacts:
                file.write(f"{contact.name},{contact.phone}\n")
        print("Contacts saved successfully.")
    
    def add_contact(self, name, phone):
        contact = Contact(name, phone)
        self.contacts.append(contact)
        self.save_contacts()
        print(f"Contact '{name}' added successfully.")
    
    def search_contact(self, name):
        for contact in self.contacts:
            if contact.name == name:
                print(f"Name: {contact.name}, Phone: {contact.phone}")
                return
        print(f"Contact '{name}' not found.")
    
    def display_contacts(self):
        if self.contacts:
            print("\nAll Contacts:")
            for contact in self.contacts:
                print(f"Name: {contact.name}, Phone: {contact.phone}")
        else:
            print("No contacts available.")

def main():
    manager = ContactManager()
    
    while True:
        print("\n--- Contact Management System ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Display All Contacts")
        print("4. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            name = input("Enter name: ")
            phone = input("Enter phone number: ")
            manager.add_contact(name, phone)
        elif choice == '2':
            name = input("Enter name to search: ")
            manager.search_contact(name)
        elif choice == '3':
            manager.display_contacts()
        elif choice == '4':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()