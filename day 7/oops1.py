# # import math

# # class Shape:  # Parent class
# #     def calc_area(self):
# #         pass

# #     def calc_peri(self):
# #         pass

# # class Circle(Shape):  # Child class
# #     def __init__(self, r):
# #         self.r = r

# #     def calc_area(self):
# #         return math.pi * self.r * self.r

# #     def calc_peri(self):
# #         return 2 * math.pi * self.r


# # c = Circle(5)
# # print("Area of circle:", round(c.calc_area(), 2))
# # print("Perimeter of circle:", round(c.calc_peri(), 2))

# # class animal: #parent class
# #     def __init__(self, name, legs):
# #         self.name = name
# #         self.legs = legs


# # class Dog(animal): #child class
# #     def display(self):
# #         print("Animal Name:", self.name)
# #         print("Number of Legs:", self.legs)
# # a1 = Dog("Dog", 4)
# # a1.display()

# # class Company:
# #     def get_company_name(self):
# #         print("This is a company")
# #         return "Microsoft"

# # class Employee (Company):

# #     def info(self):
# #         print("This is an employee")
# #         company_name = super().get_company_name()
# #         print("Working in the Company:", company_name)
# #         return "Siddharth"

# # Siddharth = Employee()    
# # print(Siddharth.info())

# # class vehicle:
# #     def vehicle_info(self):
# #         print("Inside vehicle class")

# # class car(vehicle):
# #     def car_info(self):
# #         print("Inside car class")

# # class Sportscar(car):
# #     def sportscar_info(self):
# #         print("Inside sportscar class")

# # s_car = Sportscar()
# # s_car.vehicle_info()
# # s_car.car_info()
# # s_car.sportscar_info()

# #another example of multiple inheritance
# # class family:
# #     def family_info(self):
# #         print("Inside family class")

# # class father(family):
# #     def father_info(self):
# #         print("Inside father class")

# # class mother(family):
# #     def mother_info(self):
# #         print("Inside mother class")

# # class son(father, mother):
# #     def son_info(self):
# #         print("Inside son class")

# # s = son()
# # s.family_info()
# # s.father_info()
# # s.mother_info()
# # s.son_info()


# # class Person:
# #     def person_info(self,person_name, person_age):
# #         print("This code is present inside person class")
# #         print(f"Person Name: {person_name}")
# #         print(f"Person Age: {person_age}")

# # class Company:
# #     def company_info(self, company_name, company_location):
# #         print("This code is present inside company class")
# #         print(f"Company Name: {company_name}")
# #         print(f"Company Location: {company_location}")


# # class Employee(Person,Company):
# #     def employee_info(self, skill,experience):
# #         print("This code is present inside employee class")
# #         print(f"Employee Skill: {skill}")
# #         print(f"Employee Experience: {experience}")


# # siddharth = Employee()
# # siddharth.person_info("Siddharth", 21)
# # siddharth.company_info("Microsoft", "Bangalore")
# # siddharth.employee_info("Python", 2)

# # class Student:
# #     def __init__(self, name, rollno, marks):
# #         self.name = name
# #         self.rollno = rollno
# #         self.marks = marks

# #     def display_info(self):
# #         print("Name:", self.name)
# #         print("Roll Number:", self.rollno)
# #         print("Marks:", self.marks)
# #         print("-------------------------")


# # class StudentManagementSystem:
# #     def __init__(self):
# #         self.studentsList = []

# #     def add_student(self, rollno, name, marks):
# #         student = Student(name, rollno, marks)
# #         self.studentsList.append(student)
# #         return True

# #     def display_students(self):
# #         for student in self.studentsList:
# #             student.display_info()


# # def main():
# #     system = StudentManagementSystem()
# #     system.add_student(1, "Aryan", 34)
# #     system.add_student(2, "Rohan", 45)
# #     system.display_students()


# # if __name__ == "__main__":
# #     main()

# #Encapsulation code for Student Management System
# #student info
# class Student:
#     def __init__(self, name, rollno, marks):
#         self.name = name
#         self.rollno = rollno
#         self.marks = marks

#     def display_info(self):
#         print("Name:", self.name)
#         print("Roll Number:", self.rollno)
#         print("Marks:", self.marks)
#         print("-------------------------")
# #format
# class StudentManagmentSystem:
#     def __init__(self):
#         self.studentsList = []

#     def add_student(self, rollno, name, marks):
#         student = Student(name, rollno, marks)
#         self.studentsList.append(student)
#         return True

#     def display_students(self):
#         for student in self.studentsList:
#             student.display_info()

#     def find_student(self, rollno):
#         for student in self.studentsList:
#             if student.rollno == rollno:
#                 return student
#         return None
    
# #main function to run the student management system
# def main():
#     system = StudentManagmentSystem()
#     system.add_student(1, "Aryan", 84)
#     system.add_student(2, "Rohan", 45)
#     student=system.find_student(1)
#     student.display_info()
#     #system.display_students()

# if __name__ == "__main__":
#     main()

