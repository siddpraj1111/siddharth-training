try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    result = a / b
    print("Division =", result)

except ZeroDivisionError:
    print("Invalid: Cannot divide by zero")

except ValueError:
    print("Invalid Input")



try:
    num = int(input("Enter any number: "))
    result = 100 / num
    print("Result = ", result)

except ZeroDivisionError:
    print("Don't enter 0, it will give an error")

except ValueError:
    print("Please enter numeric value.")

except NameError:
    print("Variable is not declared.")

finally : 
    print ("This block will always execute")
        