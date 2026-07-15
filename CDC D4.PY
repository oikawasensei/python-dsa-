# #strip operation

# str = "  programming  "
# print(str)
# print(str.strip()) 

# #split operator

# str = "Python is a programming language"
# print(str.split(" "))
 

 #split operator

# str = "Python is a easy programming language"

# str1 = "1,2,3,4,5,6,7"
# print(str.split(" - "))
# print(str1.split(","))

# list = str1.split(",")
# print(list)



#  #split operator

# str = "Python is a easy programming language"

# str1 = "1,2,3,4,5,6,7"
# print(str.split("  "))
# print(str1.split(","))

# list = str1.split(",")
# print(list)


#join operator -- joins list of strings into one string
# str1 = "1,2,3,4,5,6,7"
# list = str1.split(",")
# print(list)
# print("  ".join(list))

# l1 = ["mumbai", "is", "facing", "a", "natural", "calamity"]

# str2 = " ".join(l1)

# print(str2)


# # is alpha
# str = "Rahu101"
# print(str.isalpha())


# # is alpha
# str = "Rahul"
# print(str.isalpha())


# # # is alnum 
# str = "Rahul101"
# print(str.isalnum())

# # # digit
# str = "Rahul101"
# print(str.isdigit())


# def string_length_without_leading_trailing_spaces(s):
#      return len(s.strip())

# text = input("Enter a string: ")
# length = string_length_without_leading_trailing_spaces(text)
# print("Length of the string (excluding leading/trailing spaces):", length)



# s = " food "
# print(len(s.strip()))


# s = "sun is shining"
# print(s.upper())
# print(s.upper().count("S"))

# s = "hameem"
# print(s.title())
# print(s.upper().tittle())

# s = input("Enter a palindrome: ")
# if s == s[::-1]:
#     print("The string is a palindrome.")
# else:
#     print("The string is not a palindrome.")

# def count_vowel_words(sentence):
#     vowels = ('a', 'e', 'i', 'o', 'u')
#     words = sentence.split() 
    
#     count = 0
#     for word in words:
#         if word.lower() in vowels:  
#             count += 1
    
#     return count


# s = input("Enter a sentence: ")
# result = count_vowel_words(s)
# print(f"Number of words with a vowel: {result}")
# print(s.upper().count("A"),s.count("E"),s.count("I"),s.count("O"),s.count("U"))


# def count_vowels(sentence):
#     vowels = ('a', 'e', 'i', 'o', 'u')
#     words = sentence.split()  
    
#     count = 0
#     for word in words:
#         for char in word.lower():  
#             if char.startswith(vowels):  
#                 count += 1
    
#     return count

# # Example usage
# s = input("Enter a sentence: ")
# result = count_vowels(s)
# print("Number of vowels in the sentence:", result)

#tuple 
# t = (1, 2, 3, 4, 5)
# print(t)

# t = (69,)
# print(t)

# t = (1, 2, 3, 4, 5)
# print(t[0])

# t = (1, 2, 3, 4, 5)
# print(t[-1])

# t = (1, 2, 3, 4, 5)
# print(t[1:3])

# t = (1, 2, 3, 4, 5)
# print(len(t))


#set 
# s =(1,2,3)
# print(s)



# s ={1,2,3,}
# print(s.add(4))
# print(s.add(7))
# print(s.add(8))
# print(s.add(9))
# print(s.add(10))
# print(s.update([5,6]))
# print(s.remove(2))
# print(s.discard(3))
# print(s.pop())
# print(s.clear())
# print(s)

# dict = {"Name": "yashwanth", "Age": "18", "City": "hyderabad"}
# print(dict)

# # display value
# print(dict["Name"])
# print(dict["Age"])

# # update a value
# dict["Name"] = "Hameem"
# dict["Age"] = "69"
# print(dict)

# # del a key
# del dict["Age"]
# print(dict)


 







9

