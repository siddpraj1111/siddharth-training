class Student:
    def __init__(self,name,rollno,marks):
        self.__name=name
        self.__rollno=rollno
        self.__marks=marks

    def get_name(self):
        return self.__name
    def get_rollno(self):
        return self.__rollno
    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

    def set_name(self, name):
        if name.strip():
            self.__name = name
        else:
            print("Invalid name: Name cannot be empty.")

    def display_all_info(self):
        print(f"Name: {self.__name}, Roll No: {self.__rollno}, Marks: {self.__marks}")

class StudentManagementSystem:

    print("Welcome to the Student Management System")
    

    def __init__(self):
        self.studentsList = []

    def add_student(self, rollno, name, marks):
        student = Student(name, rollno, marks)
        self.studentsList.append(student)

    def find_student(self,rollno):
        for student in self.studentsList:
            if student.get_rollno() == rollno:
                return student
        return None 

    def display_students(self):
        for student in self.studentsList:
            student.display_all_info()

class main:  
    student_system = StudentManagementSystem()

    while True:
        print("Welcome to the Student Management System")
        ask = int(input("Enter 1 to add student, 2 to find student, 3 to display all students: "))
        


        match ask:
            case 1:
                rollno = int(input("Enter Roll No: "))
                name = input("Enter Name: ")
                marks = int(input("Enter Marks: "))
                student_system.add_student(rollno, name, marks)

            case 2:
                rollno = int(input("Enter Roll No to find: "))  
                student = student_system.find_student(rollno)
                if student:
                    print(student.display_All_info())
                else:
                    print("Student not found.")

            case 3:
                student_system.display_students()

            case 4:
                print("Exiting the program.")
                exit()

            case default:
                print("Invalid choice.")

if __name__ == "__main__":
    main()

