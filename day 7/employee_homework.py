#employee_name dept_name employee_id salary


class Employee:
    def __init__(self,name,dept_name,employee_id,salary):
        self.__name = name
        self.__dept_name = dept_name
        self.__employee_id = employee_id
        self.__salary = salary

    def get_employee_id(self):
        return self.__employee_id

    def get_name(self):
        return self.__name

    def get_dept_name(self):
        return self.__dept_name    

    def display_info(self):
        print(f"Name: {self.__name}, Department: {self.__dept_name}, Employee ID: {self.__employee_id}, Salary: {self.__salary}")


class EmployeeManagementSystem:
    def __init__(self):
        self.employeesList = []

    def add_employee(self,name,dept_name,employee_id,salary):
        employee = Employee(name,dept_name,employee_id,salary)
        self.employeesList.append(employee)         

    def find_employee(self,employee_id):
        for employee in self.employeesList:
                if employee.get_employee_id() == employee_id:
                    return employee.display_info()

        return None 
    def display_employees(self):
        for employee in self.employeesList:
            employee.display_info()


class main:
    employee_system_object = EmployeeManagementSystem()

    ask = int(input("\nEnter 1 to add employee, 2 to find employee, 3 to display all employees: "))

    match ask:

        case 1:
            name = input("Enter Employee Name: ")
            dept_name = input("Enter Department Name: ")
            employee_id = int(input("Enter Employee ID: "))
            salary = float(input("Enter Salary: "))
            employee_system_object.add_employee(name,dept_name,employee_id,salary)
            print("Employee added successfully.\n")

        case 2:
            name = input("Enter Employee Name to find: ")
            employee_id = int(input("Enter Employee ID to find: "))
            employee = employee_system_object.find_employee(employee_id)
            if employee:    
                print(employee)

        case 3:
            employee_system_object.display_employees()

        case 4: 
            print("Exiting the program.")
            exit()
        case default:
            print("Invalid choice. Please enter a valid option.")

if __name__ == "__main__":
    main()

    
                





