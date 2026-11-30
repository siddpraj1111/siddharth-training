# class Person:
    
#     dept =  "IT"

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age 

#     def getAge(self):
#         return self.age

# p1 = Person("Siddharth", 21)
# p2 = Person("Aryan",20)
# p3 = Person("Abhinav", 20)


# p1_name = p1.name
# print(p1_name)

# age_p1 = p1.getAge()
# print(age_p1)

# print(p1.dept)

# import math 

# ask_rad = float(input("Please Enter the Radius : "))
# class Circle : 
#     pi  = math.pi 
#     def __init__(self,radius):
#         self.radius = radius

#     def calcArea (self):
#         return round(self.pi*(self.radius**2),2)

#     def perimeter(self):
#         return round(2*self.pi*self.radius,2)
    
# circle_1 = Circle(ask_rad)

# print(circle_1.calcArea())
# print(circle_1.perimeter())

class Course_info:
    college_name = "Saraswati Education Society's Saraswati College of Engineering"

    def __init__(self,course_name,duration):
        self.course_name = course_name
        self.duration = duration

    def ShowInfo(self):
        print(f'My course name is {self.course_name} and is of {self.duration} hours and i belong to college {self.college_name}')


siddharth = Course_info("Data Science", 30)

siddharth.ShowInfo()

