# A program for you to calculate the length of a string.
a = "My name is Adrian Pagsuyuin"
print(len(a))

#  A program counts the number of characters in a string.
b = "from BSIT-1V in PTC"
print(len(a))

#A program to get a string from a given string where all occurrences of its first char have been changed to '$', except the first char itself.
word = "adrian"
first_char = word[0]
modified_word = word.replace(first_char, '$')
final_result = first_char + modified_word[1:]
print(final_result)

#A program to get a single string from two given strings, separated by a space and swap the first two characters of each string.
c = "apple"
d = "bread"
new_c = d[:2] + c[2:]
new_d = c[:2] + d[2:]
result = new_c + " " + new_d
print(result)

# Using + Concatenate Strings in Python using 4 variables concatenate them with spaces
word1 = "Coding"
word2 = "makes"
word3 = "everything"
word4 = "possible"
sentence = word1 + " " + word2 + " " + word3 + " " + word4
print(sentence)

# Using + Concatenate Strings in Python get two strings from user input and concatenate them
string1 = input("Enter first string: ")
string2 = input("Enter second string: ")
result = string1 + " " + string2
print("The combined string is: " + result)

# Using + Concatenate in Python using your name and your age in a paragraph
name = "Adrian"
age = 19
paragraph = "My name is " + name + " and I am " + str(age) + " years old."
print(paragraph)
