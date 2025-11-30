import json
import os
from datetime import datetime
from collections import Counter

FILENAME = "people_data.json"
people = []


def load_data():
    global people
    if os.path.exists(FILENAME):
        try:
            with open(FILENAME, 'r') as file:
                people = json.load(file)
            print("Data loaded successfully!")
        except json.JSONDecodeError:
            print("Error reading data file. Starting fresh.")
            people = []
    else:
        print("No existing data found. Starting fresh.")

def save_data():
    try:
        with open(FILENAME, 'w') as file:
            json.dump(people, file, indent=4)
        print("✓ Data saved successfully!")
    except Exception as e:
        print(f"Error saving data: {e}")


def get_valid_name():

    while True:
        name = input("Enter name: ").strip()
        if name:
            return name
        print("❌ Name cannot be empty! Please try again.")

def get_valid_age():

    while True:
        try:
            age = int(input("Enter age: "))
            if 0 <= age <= 150:
                return age
            print("❌ Please enter a valid age between 0 and 150!")
        except ValueError:
            print("❌ Age must be a number! Please try again.")

def get_valid_city():
    while True:
        city = input("Enter city: ").strip()
        if city:
            return city
        print("❌ City cannot be empty! Please try again.")

def get_hobbies():

    hobbies_input = input("Enter hobbies (comma-separated): ").strip()
    return [hobby.strip() for hobby in hobbies_input.split(',') if hobby.strip()]

def get_next_id():
    """Generate next available ID"""
    if not people:
        return 1
    return max(person['id'] for person in people) + 1



def display_person(person):
    """Display a single person's information in formatted output"""
    print(f"\n ID: {person['id']}")
    print(f" Name: {person['name']}")
    print(f"Age: {person['age']} years")
    print(f"City: {person['city']}")
    print(f"Hobbies: {', '.join(person['hobbies']) if person['hobbies'] else 'No hobbies listed'}")
    print(f"Added on: {person.get('created_at', 'N/A')}")

def display_header(title):
    """Display a formatted header"""
    print("\n" + "="*50)
    print(title.center(50))
    print("="*50)

def display_separator():
    """Display a separator line"""
    print("-" * 50)


def add_person():
    display_header("ADD NEW PERSON")
    
    name = get_valid_name()
    age = get_valid_age()
    city = get_valid_city()
    hobbies = get_hobbies()
    
    person = {
        'id': get_next_id(),
        'name': name,
        'age': age,
        'city': city,
        'hobbies': hobbies,
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    people.append(person)
    save_data()
    print(f"\n✓ {name} added successfully!")

def display_all():
    
    if not people:
        print("\n📭 No records found. Add some people first!")
        return
    
    display_header("ALL RECORDS")
    
    for person in people:
        display_person(person)
        display_separator()

def search_person():
    
    if not people:
        print("\n📭 No records to search!")
        return
    
    search_name = input("\nEnter name to search: ").strip().lower()
    found = False
    
    display_header("SEARCH RESULTS")
    
    for person in people:
        if search_name in person['name'].lower():
            display_person(person)
            display_separator()
            found = True
    
    if not found:
        print(f"\n No person found with name containing '{search_name}'")

def find_person_by_id(person_id):
    
    for person in people:
        if person['id'] == person_id:
            return person
    return None

def update_person():
    
    if not people:
        print("\n📭 No records to update!")
        return
    
    display_all()
    
    try:
        person_id = int(input("\nEnter ID of person to update: "))
        person = find_person_by_id(person_id)
        
        if not person:
            print(" Person not found!")
            return
        
        print("\nLeave blank to keep current value")
        
        name = input(f"Enter new name [{person['name']}]: ").strip()
        if name:
            person['name'] = name
        
        age_input = input(f"Enter new age [{person['age']}]: ").strip()
        if age_input:
            try:
                age = int(age_input)
                if 0 <= age <= 150:
                    person['age'] = age
                else:
                    print("Invalid age range, keeping old value")
            except ValueError:
                print("Invalid age, keeping old value")
        
        city = input(f"Enter new city [{person['city']}]: ").strip()
        if city:
            person['city'] = city
        
        hobbies_input = input(f"Enter new hobbies [{', '.join(person['hobbies'])}]: ").strip()
        if hobbies_input:
            person['hobbies'] = [h.strip() for h in hobbies_input.split(',') if h.strip()]
        
        save_data()
        print("\n✓ Person updated successfully!")
        
    except ValueError:
        print(" Invalid ID! Please enter a number.")

def delete_person():
    
    if not people:
        print("\n📭 No records to delete!")
        return
    
    display_all()
    
    try:
        person_id = int(input("\nEnter ID of person to delete: "))
        person = find_person_by_id(person_id)
        
        if not person:
            print(" Person not found!")
            return
        
        confirm = input(f"Are you sure you want to delete {person['name']}? (yes/no): ").strip().lower()
        if confirm == 'yes':
            people.remove(person)
            save_data()
            print(f"\n✓ {person['name']} deleted successfully!")
        else:
            print("Deletion cancelled.")
            
    except ValueError:
        print("Invalid ID! Please enter a number.")


def calculate_average_age():
    if not people:
        return 0
    return sum(person['age'] for person in people) / len(people)

def get_unique_cities():
    return set(person['city'] for person in people)

def get_all_hobbies():
    all_hobbies = []
    for person in people:
        all_hobbies.extend(person['hobbies'])
    return all_hobbies

def get_most_popular_hobbies(hobbies, top_n=3):
    if not hobbies:
        return []
    hobby_count = Counter(hobbies)
    return hobby_count.most_common(top_n)

def display_statistics():
    if not people:
        print("\n No records to show statistics!")
        return
    
    display_header("STATISTICS")
    
    total = len(people)
    avg_age = calculate_average_age()
    cities = get_unique_cities()
    all_hobbies = get_all_hobbies()
    
    print(f" Total Records: {total}")
    print(f" Average Age: {avg_age:.1f} years")
    print(f" Cities Represented: {len(cities)}")
    print(f" Total Hobbies Listed: {len(all_hobbies)}")
    
    if all_hobbies:
        most_common = get_most_popular_hobbies(all_hobbies, 3)
        print(f"\n Most Popular Hobbies:")
        for hobby, count in most_common:
            print(f"   - {hobby}: {count} person(s)")


def display_menu():
    """Display the main menu"""
    display_header("PERSONAL INFORMATION MANAGER")
    print("1. Add New Person")
    print("2. Display All Records")
    print("3. Search Person")
    print("4. Update Person")
    print("5. Delete Person")
    print("6. Show Statistics")
    print("7. Exit")
    print("="*50)

def get_menu_choice():
    return input("Enter your choice (1-7): ").strip()

def handle_menu_choice(choice):
    """Handle the user's menu choice and return True to continue, False to exit"""
    if choice == '1':
        add_person()
    elif choice == '2':
        display_all()
    elif choice == '3':
        search_person()
    elif choice == '4':
        update_person()
    elif choice == '5':
        delete_person()
    elif choice == '6':
        display_statistics()
    elif choice == '7':
        print("\n👋 Thank you for using Personal Information Manager!")
        print("All data has been saved to", FILENAME)
        return False
    else:
        print("\n Invalid choice! Please enter a number between 1 and 7.")
    
    return True



def main():
    """Main program loop"""
    load_data()
    
    running = True
    while running:
        display_menu()
        choice = get_menu_choice()
        running = handle_menu_choice(choice)


if __name__ == "__main__":
    main()