class Student:
    def __init__(self):
        self.name = ""
        self.roll = 0
        self.marks = 0.0

    def input_data(self):
        self.name = input("Enter Name: ")
        self.roll = int(input("Enter Roll No: "))
        self.marks = float(input("Enter Marks: "))

    def display_data(self):
        print("\n--- Student Details ---")
        print("Name:", self.name)
        print("Roll No:", self.roll)
        print("Marks:", self.marks)


# Create object and call methods
s = Student()
s.input_data()
s.display_data()
