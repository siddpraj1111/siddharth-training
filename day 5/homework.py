# 1. create a student dictionary to store a student's details:
# 		Name: Rahul
# 		Age: 20
# 		Branch: Computer Engineering

student = {
    "name" : "Rahul",
    "age" : 20 , 
    "Branch" : "Computer Engineering"
}
		
# 	i) Display the complete dictionary.
print(student)
# 	ii) Write a program to display the student's age using the key Age.
print(student["age"])	
# 2. Create a dictionary named products with the following data:
# 		'Laptop': 50000,
# 		'Mouse': 500,
# 		'Keyboard': 1000
products = {
    'Laptop': 50000,
	'Mouse': 500,
	'Keyboard': 1000
}
# 		i) display the price of Mouse.
print(products["Mouse"])
# 		ii) update price of keyboard to 1200
products["Keyboard"] = 1200
print(products["Keyboard"])		
# 3.Write a function calculate_grade() that accepts marks and returns:
def calculate_grade():
    marks = int(input("Enter your makrs : "))
    if marks>=90:
        print("You have got A grade")
    elif marks>=75:
            print("You have got B grade")
    elif marks>=50:
            print("You have got C grade")
    elif marks<50:
            print("You have got F grade")

# 	A for marks >= 90
# 	B for marks >= 75
# 	C for marks >= 50
# 	F for marks < 50
	
# # 4. Write a function reverse_number() that accepts an integer and returns the reversed number.
def reverse_number(num):
    rev = 0
    while num > 0:
        rem = num % 10
        rev = rev * 10 + rem
        num = num // 10
    return rev
num = int(input("Enter a number: "))
result = reverse_number(num)
print("Reverse Number:", result)
