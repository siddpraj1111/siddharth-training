num_list = [12,2.34,5,43,33,22,12,22,12,34,33,36,57,89,99,123,15,16,17]

count_even = 0
count_odd = 0
for num in num_list:
    if num % 2 == 0:
        
        count_even += 1
    else:
        
        count_odd += 1

print(f'Number of even numbers: {count_even}')
print(f'Number of odd numbers: {count_odd}')