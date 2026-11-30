list = [12,20,34,56,23,99]

greatest = list[0]

for num in list:
    if num > greatest:
        greatest = num  


print(f'The greatest number is {greatest}')     


#smallest number 
list = [12,20,34,56,23,99]

smallest = list[0]

for num in list:
    if num < smallest:
        smallest = num  


print(f'The smallest number is {smallest}')     