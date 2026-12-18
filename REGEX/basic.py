# Regex is the python module that provides support for regular expressions. It allows you to search for patterns in strings, replace text, and perform complex string manipulations.

# """
# example usage:
# \d -> used for matching any digit character (0-9)
# \w -> used for matching any word character (a-z, A-Z, 0-9, _)
# \s -> used for matching any whitespace character (space, tab, newline)
# \b -> used for matching a word boundary
# [abc] -> used for matching any character in the set (a, b, or c)
# [A-Z] -> used for matching any uppercase letter (A-Z)
# [a-z] -> used for matching any lowercase letter (a-z)
# """

# 1. find the integer in the string 
import re
text =" this is the string with 10 2 3 4 and 5678"

pattern = r'\d+'
result = re.findall(pattern, text)
print(result)  # Output: ['10', '2', '3', '4', '5678']

# 1.A find the first integer in the string
result1 = re.search(pattern, text)

print(result1.group())  # Output: '1'

# 1.B fin the integer in the 2-8
text1 = " this is the string with 10 2 3 4 and 5678"
pattern1 = r'\b[2-8]\b'
result1 = re.findall(pattern1, text1)
print(result1)  # Output: ['2', '3', '4']

# 2. find the with range in digit like numbers between 100 and 999
text2 = "The numbers are 50, 150, 250, 350, 450, 550, 650, 750, 850, 950 ,008"
pattern2= r'\b[1-9]\d{2}\b'
# here \b[1-9] number should be the 1-9 range 
# here \d{2} means the next two digit can be any digit from 0-9
#\b is used to match the word boundary so that it doesn't match number like 008 which is no in the range of 100-999
result2 = re.findall(pattern2, text2)
print(result2)  # Output: ['150', '250', '350', '450', '550', '650', '750', '850', '950']

# 3.find the all number that are range in 150-250
# text3 = "The numbers are 50, 150,160,180,290,  250, 350, 450, 550, 650, 750, 850, 950 ,008"
# pattern3= r'\b[1-2]\d{2}\b'
# print(re.findall(pattern3, text3))  # Output: ['150', '250']