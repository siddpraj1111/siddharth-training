#printing a statement 
print("Hello World") 

#Comparing two numbers 
a = int (input ("Enter a number: ")) 
b = int (input ("Enter b number: "))

if (a>b) :
    print(f'{a} is  greater thab {b}')
elif(a==b):
    print('Both numbers are equal')
else:
    print(f'{b} is greater than {a}')

#Checking age for the eligibility to vote 

age = int(input("Please Enter your age : "))

criteria_age = 18

if (age>=criteria_age):
    ("You are eligible to vote")
elif(age >=0 and age <= criteria_age ):
    print("You are Underage")   
else : 
   print ("Please enter a valid number") 