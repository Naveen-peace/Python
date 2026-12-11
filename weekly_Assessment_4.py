'''1. Student Marks Analysis Using Functions 
Problem Statement: 
Write a Python program using a function to calculate a student's total marks, average, and 
grade. 
Requirements: 
1. Get marks for 5 subjects from the user. 
2. Create a function calculate_total() to calculate total marks. 
3. Create a function calculate_average() to calculate average marks. 
4. Create a function find_grade() to determine the grade. 
5. Display the total, average, and grade. 
Grade Conditions: 
● Average >= 90: Grade A 
● Average >= 75: Grade B 
● Average >= 50: Grade C 
● Below 50: Grade F 
Sample Output: 
None 
Total Marks: 420 
Average: 84.0 
Grade: B'''

mark = []
count = 0

for std_mark in range(0,5):
    marks = float(input(f"Enter {std_mark + 1} mark: "))
    mark.append(marks)
    count = count + 1

def calculate_total(mark):
    total_mark = sum(mark)
    return total_mark
final_mark = calculate_total(mark)
    
def calculate_average(total):
    average = total/len(mark)
    return average
avg = calculate_average(final_mark)

def find_grade(avg):
    grade = ""
    if avg >= 90 and avg <= 100:
        grade = "A"
    elif avg >= 75:
        grade = "B"
    elif avg >= 50:
        grade = "c"
    else:
        grade = "F"
    return grade
final_grade = find_grade(avg)

print(f"Total mark : {final_mark}")
print(f"Average mark : {avg}")
print(f"Grade : {final_grade}")

''' 4. String Analysis Using Functions 
Problem Statement: 
Write a Python program using functions to analyze a given string. 
Requirements: 
Create separate functions to: 
1. Count vowels in the string. 
2. Count consonants in the string. 
3. Count digits in the string. 
4. Count spaces in the string. 
5. Reverse the given string. 
Sample Input: 
None 
Enter a string: Python Programming 123 
Expected Output: 
None 
Vowels: 4 
Consonants: 14 
Digits: 3 
Spaces: 2 
Reversed String: 321 gnimmargorP nohtyP '''

word = input("Enter a sentence with space andd special_char and num: ")

def find_word(words):
    vowels =0
    consonants = 0
    digits = 0
    space = 0
    reverse =""
    for i in word:
        if i in "aeiou":
            vowels += 1
        elif i not in "aeiou":
            consonants += 1
        elif i.isdigit():
            digits += 1
        elif i.isspace():
            space += 1
        else:
           reverse += i.sorted(reverse = True)
    return vowels,consonants,digits,space,reverse
result = find_word(word)
vowels,consonants,digits,space,reverse = result
print(f"vowels: {vowels}")
print(f"cosonants: {consonants}")
print(f"digits: {digits}")
print(f"space: {space}")
print(f"reverse: {reverse}")

'''5. Removing All Whitespace in a String 
1. Using `replace '''

string = 'Python Programming 123'
result = string.replace(" ","")
print(result)

''' Comparing Two Strings for ANAGRAMS'''
name_1 = "listen"
name_2 = "silent"

def anagram(name1,name2):
    final_name_1 = "".join(name1.split())
    final_name_2 = "".join(name2.split())

    if sorted(final_name_1) and sorted(final_name_2):
        return "Anagram"
    else:
        return "it's not Anagram"
output = anagram(name_1,name_2)
print(output)

'''Counting VOWELS in a Given Word'''

words = "Python Programming 123"
def find_vowels(letter):
    vowels = 0
    cosonants = 0
    for i in letter:
        if i in "aeiou":
            vowels += 1
        else:
            cosonants += 1
    return vowels,cosonants
final_output = find_vowels(words)
vowels,cosonants = final_output
print(f"VOWELS: {vowels}")
print(f"COSONANTS: {cosonants}")

'''3. Find the Second Largest Number Using a Function 
Problem Statement: 
Write a Python program to find the second-largest unique number in a list using a function. 
Requirements: 
1. Get numbers from the user. 
2. Store the numbers in a list. 
3. Create a function second_largest(). 
4. Do not use the built-in sort() or sorted() functions. 
5. Find and return the second-largest unique number. 
Sample Input: 
None 
Enter numbers: 10 45 20 80 60 80 
Expected Output: 
None 
Largest Number: 80 
Second Largest Number: 60'''

number = []


for i in range(0,5):
    num = int(input(f"Enter a number{i + 1}:"))
    number.append(num)

def second_largest(find):
    max_num = number[0]
    second_max = number[0]
    
    for i in number:
        if i > max_num :
            second_max = max_num
            max_num = i
        elif i < max_num and i > second_max:
            second_max = i
    return max_num,second_max
            
output = second_largest(number)
max_num , second_max = output
print(f"max num: {max_num}")
print(f"second max num: {second_max}")
