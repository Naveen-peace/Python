'''Question 1: 
Remove Duplicate Characters from a String Problem Statement: 
Write a Python program to remove duplicate characters from a given string without using the set() function.
Input: 
word = "programming" 
Expected Output: 
progamin '''

word = "programming" 
output = ""
for i in range(len(word)):
    if word[i] not in output:
        output = output + word[i]
print(output)

'''Question 2:
Find the Sum of All Digits in a Number Problem Statement:
Write a Python program to calculate the sum of all digits in a given number using a while loop. 
Input: 
number = 12345 
Expected Output:
15 '''

number = 12345
output = 0

while number > 0:
    last_num = number % 10
    output = output + last_num
    number = number // 10

print(output)

'''Question 3:
Separate Even and Odd Numbers from a List Problem Statement:
Write a Python program to separate even and odd numbers from a given list and store them in two different lists.
Input: 
numbers = [12, 7, 9, 20, 15, 8, 3, 10]
Expected Output:
Even Numbers: [12, 20, 8, 10]
Odd Numbers: [7, 9, 15, 3] '''

numbers = [12, 7, 9, 20, 15, 8, 3, 10]
Even_Numbers = []
Odd_Numbers = []

# first i use len() to get total length num in numbers
for i in range(len(numbers)):
    if numbers[i] % 2 == 0: # then i use if else to check its even or odd using % module 
        Even_Numbers.append(numbers[i]) # then i use .append to store a even number in seprate list
    else:
        Odd_Numbers.append(numbers[i]) # then i use .append to store a odd number in seprate list
        
print(f"Even Numbers: {Even_Numbers}")
print(f"Odd Numbers: {Odd_Numbers}")

'''Question 4:
Check Whether a String is a Palindrome Problem Statement:
Write a Python program to check whether a given string is a palindrome or not without using any built-in reverse function or slicing.
Input:
word = "madam"
Expected Output:
madam is a Palindrome'''

word = "madam"
reverse = ""
# i use range function to reverse a word getting a length from word using len 5 in range it start 5 end 0 its total 6 so i use -1 to get 5
for i in range(len(word)-1,-1,-1): 
    reverse = reverse + word[i]

if word == reverse:
    print("madam is a Palindrome")
else:
    print("madam is not a Palindrome")

'''Question 5:
Find the Second Largest Number in a List Problem Statement:
Write a Python program to find the second-largest distinct number in a list without using the sort() or sorted() functions.
Input:
numbers = [10, 45, 23, 89, 67, 89, 34] 
Expected Output: 
Second Largest Number: 67 '''        

numbers = [10, 45, 23, 89, 67, 89, 34] 
max_num = numbers[0]
second_max_num = numbers[0]


for i in numbers:
    # i am using if else to find max number 
    if i > max_num:
        # it use to store the second max value when the current max is 23 and new max is 45 means 23 will store in second max num
        second_max_num = max_num
        # it store a max num in numbers list
        max_num = i
        
    # first it's check 34 < 89 and 34 > 67 = false 
    elif i < max_num and i > second_max_num:
        second_max_num = i
        
print(second_max_num)
