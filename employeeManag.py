# Step 1 - Plan the Data Storage
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Riya', 'age': 35, 'department': 'IT', 'salary': 75000},
    103: {'name': 'Arjun', 'age': 42, 'department': 'Sales', 'salary': 60000}
}
1
def add_employee():
    """
    Step 3 - Add Employee Functionality
    Prompts the user for employee details, validates the ID, and adds the new employee to the dictionary.
    """
    print("\n--- Add Employee ---")
    while True:
        try:
            emp_id = int(input("Enter Employee ID: "))
            if emp_id in employees:
                print("Error: This Employee ID already exists. Please enter a unique ID.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a numerical Employee ID.")

    name = input("Enter Employee Name: ")
    while True:
        try:
            age = int(input("Enter Employee Age: "))
            break
        except ValueError:
            print("Invalid input. Please enter a numerical age.")

    department = input("Enter Employee Department: ")
    while True:
        try:
            salary = float(input("Enter Employee Monthly Salary: "))
            break
        except ValueError:
            print("Invalid input. Please enter a numerical salary.")

    employees[emp_id] = {
        'name': name,
        'age': age,
        'department': department,
        'salary': salary
    }
    print(f"\nEmployee with ID {emp_id} successfully added.")

def view_employees():
    """
    Step 4 - View All Employees
    Displays all employees in a formatted table.
    """
    print("\n--- View All Employees ---")
    if not employees:
        print("No employees available.")
        return

    print(f"{'ID':<10}{'Name':<20}{'Age':<10}{'Department':<15}{'Salary':<10}")
    print("-" * 65)
    for emp_id, details in employees.items():
        print(f"{emp_id:<10}{details['name']:<20}{details['age']:<10}{details['department']:<15}{details['salary']:'<10.2f'}")

def search_employee():
    """
    Step 5 - Search for an Employee by ID
    Prompts for an ID and displays the employee's details if found.
    """
    print("\n--- Search for Employee ---")
    try:
        emp_id = int(input("Enter the Employee ID to search for: "))
    except ValueError:
        print("Invalid input. Please enter a numerical Employee ID.")
        return

    if emp_id in employees:
        details = employees[emp_id]
        print(f"\nEmployee Found:")
        print(f"ID: {emp_id}")
        print(f"Name: {details['name']}")
        print(f"Age: {details['age']}")
        print(f"Department: {details['department']}")
        print(f"Salary: ${details['salary']:.2f}")
    else:
        print("Employee not found.")

def main_menu():
    """
    Step 2 - Define the Menu System
    Displays the main menu and handles user input to call the appropriate functions.
    Step 6 - Exit the Program
    """
    while True:
        print("\n--- Employee Management System Menu ---")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee by ID")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("\nThank you for using the Employee Management System. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main_menu()