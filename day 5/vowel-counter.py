text = input("Enter the text you want to count the vowels for: ")
vowels = "aeiou"
count = 0 
vowel_list = []
for char in text:
    if char.lower() in vowels:
        vowel_list.append(char)
        count += 1  

print(f'The number of vowels in the text is {count}')
print(f'The vowels in the text are: {vowel_list}')

unique_vowels = set(vowel_list)
print(f'The unique vowels in the text are: {unique_vowels}')

