numbers = input("Enter the numbers you want with spaces in between:")
numbers = list(map(int,numbers.split()))

max_number = max(numbers)

print(f'The greatest number is {max_number}')