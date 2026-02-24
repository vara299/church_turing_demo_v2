class Employee:
    def __init__(self, eid, name, salary):
        self.eid = eid
        self.name = name
        self.salary = salary


class EMS:
    def __init__(self):
        self.employees = []

    def add_employee(self):
        eid = input("Enter ID: ")
        name = input("Enter Name: ")
        salary = float(input("Enter Salary: "))
        self.employees.append(Employee(eid, name, salary))
        print("✅ Employee added successfully!")

    def display_all(self):
        if not self.employees:
            print("No employees to display!")
            return
        print("\n--- Employee List ---")
        for e in self.employees:
            print(f"ID: {e.eid}, Name: {e.name}, Salary: {e.salary}")

    def search_employee(self, eid):
        for e in self.employees:
            if e.eid == eid:
                print(f"\nFound Employee -> Name: {e.name}, Salary: {e.salary}")
                return
        print("Employee not found!")


# Main Program
ems = EMS()

while True:
    print("\n1. Add Employee")
    print("2. Display All Employees")
    print("3. Search Employee")
    print("4. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        ems.add_employee()
    elif ch == 2:
        ems.display_all()
    elif ch == 3:
        search_id = input("Enter ID to search: ")
        ems.search_employee(search_id)
    elif ch == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Please try again.")
1