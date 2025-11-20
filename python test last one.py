

class Employee:
    def __init__(self,id,name,age,department,salary):
        self.id = id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary

    def show_data(self):
        print(f"The ID is {self.id}, the name is {self.name},the age is {self.age}, the Department is {self.department}, and the salary is {self.salary}.")

while True :
    A=input("Please enter your id: ")
    B=input("Please enter your name: ")
    C=input("Please enter your age: ")
    D=input("Please enter your department: ")
    E=input("Please enter your salary: ")
    Emp1 = Employee(A,B,C,D,E)
    Emp1.show_data()

    choice = input("If you want to quit type exit: ")
    print(choice)
    if choice == "exit":
        break