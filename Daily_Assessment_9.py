"""
1. Multiple Inputs – Multiplication

Read two numbers in a single line and print their product.

Example:
Input: 8 7
Output: Product = 56
"""
a,b = input("enter a number:").split()
a = int(a)
b= int(b)
result = a*b
print(f"Product: {result}")

'''
Area of a Rectangle

Read the length and width and calculate the area.

Example:
Input:
Length: 12
Width: 5

Output: Area = 60
'''

l,w = input("enter a number:").split()
area = int(l) * int(w)
print(f"Area: {area}")

'''
Average of Three Numbers

Read three numbers in one line and calculate their average.

Example:
Input: 20 30 40
Output: Average = 30
'''

a,b,c = input("enter a number:").split()
average = (int(a) + int(b) + int(c))/3
print(f"Average: {average}")

'''
. ASCII Value of a Character

Read one character and print its ASCII value. Also print the character represented by ASCII value 66.

Example:
Input: B
Output:
ASCII value of B is 66
Character with ASCII 66 is B
'''

char = input("enter a character:").upper()
print(f"ASCII value of {char} is {ord(char)}")

'''
Mathematical Calculations
5. Kilometers to Miles

Convert kilometers into miles.

Formula: miles = km * 0.621371

Example:
Input: 10
Output: 10 km = 6.21 miles
'''

km = float(input("enter a kilometers:"))
m = 0.621371
miles = km * m
print(f"kilometers {km} miles {miles:.2f}")

'''
Celsius to Fahrenheit

Convert Celsius into Fahrenheit.

Formula: F = C * 9/5 + 32

Example:
Input: 30
Output: 30°C = 86°F
'''

c = int(input("enter a Celsius number:"))
f = c * 9/5 + 32
print(f"Output: {c}°C = {f}°F")

'''
Leap Year Check

Read a year and check whether it is a leap year.

Example:
Input: 2024
Output: 2024 is a leap year
'''

year = int(input("Enter a year:"))
if year % 400 == 0 or (year % 4 == 0 and year % 100 !=0 ):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

'''
Sum of First N Natural Numbers

Read a number N and calculate the sum from 1 to N using a loop.

Example:
Input: 7
Output: Sum = 28
'''

n = int(input("Enter a number:"))
total = 0
for i in range(1,n+1):
    total += i
print(f"natural num is {n} sum of natural num {total}")

'''
Loops and Number Programs
9. Reverse Counting

Print numbers from 15 down to 1 using a loop.

Expected output:
15 14 13 12 11 10 9 8 7 6 5 4 3 2 1
'''

n = int(input("Enter a number:"))
for i in range(n,0,-1):
    print(i,end=" ")

n = int(input("Enter a number:"))
i = n
while i >= 0:
    print(i,end=" ")
    i = i - 1

'''
Factorial of a Number

Read a number and calculate its factorial using a loop.

Example:
Input: 5
Output: 5! = 120
'''

n = int(input("Enter a number:"))
f = 1
for i in range(1,n+1):
    f *= i
print(f)

'''
Fibonacci Series

Print the first N Fibonacci numbers.

Example:
Input: 7
Output: 0 1 1 2 3 5 8
'''

n = int(input("Enter a number:")) 
a,b = 0,1
for i in range(n):
    print(a,end=" ")
    a,b = b,a+b

'''
String and Binary Programs
13. Binary to Decimal

Convert a binary number into decimal without using int(binary, 2).

Example:
Input: 1011
Output: Decimal value: 11
'''

n = input("Enter a binary number:") 
decimal = 0
for i in n:
    decimal = decimal*2 + int(i) 
print(f"decimal value: {decimal}") 

'''
Reverse a String

Read a string and print it in reverse order.

Example:
Input: python
Output: nohtyp
'''

value = input("Enter a name:")
reverse = ''
reverse2= ""
for i in range(len(value)-1,-1,-1):
    reverse += value[i]
print(reverse)

for i in value:
    reverse2 = i + reverse2
print(reverse2)

reverse3 = ''.join(reversed(value))
print(reverse3)

'''
Count Vowels

Count how many vowels (a, e, i, o, u) are present in a string. Ignore uppercase/lowercase differences.

Example:
Input: Education
Output: Vowels: 5
'''

value = input("Enter a name:").lower()
count = 0
for char in value:
    if char in "aeiou":
        count += 1
print(f"Vowels: {count}")

'''
Palindrome Check

Check whether a given word reads the same forward and backward.

Example:
Input: level
Output: It is a palindrome
'''

value = input("Enter a name:").lower()
if value == value[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")


reverse = "".join(reversed(value))
if value == reverse:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
