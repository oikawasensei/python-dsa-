# def counts_characters(text):
#     counts = {}
#     for ch in text:
#         if ch in counts:
#             counts[ch] = counts[ch]+1
#         else:
#             counts[ch] = 1
#     return counts

# print(counts_characters("hello"))

# def count_characters(text):
#     counts = {}
#     for ch in text:
#         if ch in counts:
#             counts[ch] = counts[ch] + 1
#         else:
#             counts[ch] = 1
#     return counts

# def is_anagram(str1, str2):
#     return count_characters(str1) == count_characters(str2)

# print(is_anagram("silent","listen"))

# def remove_spaces(str):
#     new_str = ""
#     for ch in str:
#         if ch != " ":
#            new_str = new_str + ch 

#     return new_str

# print(remove_spaces("python is an easy programing language"))

#first non repeating character
# def non_repeating_ch(text):
#     counts = {}
#     for ch in text:
#         if ch in counts:
#             counts[ch] = counts[ch] + 1
#         else:
#             counts[ch] = 1
#     for ch in text:
#         if counts [ch] == 1:
#             return ch 
#     return None

# print("The first non repetating character is:",non_repeating_ch("python is an easy programing language"))

# # is pangram

# def is_pangram(str):
#     str = str.lower()
#     print (str)
#     letters = "abcdefghijklmnopqrstuvwxyz"
#     if str=="":
#         return False
#     for ch in letters:
#         if ch not in str:
#             return False
#     return True

# print(is_pangram("The quick brown fox jumps over the lazy dog"))












































    

  
