
vowels = "aeiou"

text = input("Enter a string: ")

for char in text:
    if char.lower() in vowels:
        print(char, end=" ")
    

