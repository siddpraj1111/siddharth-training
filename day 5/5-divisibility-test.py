# num_list = input("Enter the numbers you want to check the divisibility: ")
# num_list = list(map(int,num_list.split()))

# for num in num_list:
#     if num % 5 == 0:
#         print(f'{num} is divisible by 5')
#     else:
#         print(f'{num} is not divisible by 5')

num_list = [10,22, 25, 66 ,60, 100, 35,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20]
list_five= []

for num in num_list:
    if num % 5 == 0:
        print(f'{num} is divisible by 5')
        list_five.append(num)
    else:
        print(f'{num} is not divisible by 5')


list_five = set(list_five)        

print(f'The numbers divisible by 5 are: {list_five}')