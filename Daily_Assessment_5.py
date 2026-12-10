'''1. Find Whether Two Strings Are Anagrams 
Problem Statement: 
Write a Python program to check whether two given strings are anagrams of each other. 
Requirements: 
1. Get two strings from the user. 
2. Ignore uppercase and lowercase differences. 
3. Ignore spaces between words. 
4. Compare both strings. 
5. Print Anagram if both strings contain the same characters; otherwise, print Not 
Anagram. 

Sample Input: 
Enter first string: Dormitory 
Enter second string: Dirty room 

Expected Output: 
Anagram '''

name_1 = input("Enter a name1: ").lower()
name_2 = input("Enter a name2: ").lower()

def method(name_1,name_2):
    name_1 = name_1.replace(" ","")
    name_2 = "".join(name_2.split())
    if sorted(name_1) == sorted(name_2):
        return "Anagram"
    else:
        return "Not Anagram"

final_result = method(name_1,name_2)
print(final_result)

#method 2 practice
def anagrams(str_1,str_2):
    str_1 = ''.join(str_1.split()).upper()
    str_2 = ''.join(str_2.split()).upper()
    if sorted(str_1) == sorted(str_2):
        final = True
    else:
        final = False
    return str_1,str_2,final
result = anagrams(str_1 = "ea r t h",str_2 = "he ar t ")
print(result)

'''2. Count Different Types of Characters in a String 
Problem Statement: 
Write a Python program to count the following characters in a given string. 
Requirements: 
1. Count the number of uppercase letters. 
2. Count the number of lowercase letters. 
3. Count the number of digits. 
4. Count the number of spaces. 
5. Count the number of special characters. 

Sample Input: 
Enter a string: Python@123 Hello! 

Expected Output: 
Uppercase Letters: 2 
Lowercase Letters: 9 
Digits: 3 
Spaces: 1 
Special Characters: 2'''

mixed_char = input("Enter a mixed words along with Upper,Lower,space and @#$%^&*()_+}{?><':")

def find_count(mixed_char):
    upper = 0
    lower = 0
    space = 0
    number = 0
    special_char = 0
    for char in mixed_char:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif char.isspace():
            space += 1
        elif char.isdigit():
            number += 1
        else:
            special_char += 1
    return upper,lower,space,number,special_char
    
final_result = find_count(mixed_char)
upper, lower, space, number, special_char = final_result
print(f"upper: {upper}\nlower: {lower}\nspace: {space}\nnumber: {number}\nspecial_char: {special_char}")

'''3. Print a Diamond Pattern Using Stars 
Problem Statement: 
Write a Python program to print a diamond pattern based on the number of rows entered by 
the user. 
Requirements: 
1. Get an odd number from the user. 
2. Use nested for loops. 
3. Print the upper half of the diamond. 
4. Print the lower half of the diamond. 
5. Maintain proper spacing to form a symmetrical diamond. 

Sample Input: 
Enter an odd number: 5 

Expected Output: 
    * 
   *** 
  ***** 
 ******* 
********* 
 ******* 
  ***** 
   *** 
    * '''

#infinite run when even num is given
while True:
    num = int(input("Enter a odd number: "))
    def diamond(n):
        for i in range(n):
            for j in range (i,n-1):
                print(' ',end="")
            for k in range (i * 2 +1):
                print("*",end="")
            print("")
        for i in range(n-1,-1,-1):
            for j in range (n-i):
                print(' ',end="")
            for k in range (i * 2 -1):
                print("*",end="")
            print("")

    if num % 2 !=0 :
        diamond(num)
        break
    else:
        print("please enter a odd number")

#difference in range
num = int(input("enter a odd number:"))
def pyramid(n): 
    for i in range(n): 
        for j in range(i,n-1): 
            print('-', end="") 
        for j in range(i *2+1): 
            print("*" , end="") 
        print("")
    for i in range(n-2,-1,-1): 
        for j in range(n-i-1): 
            print(" ", end="") 
        for j in range(i *2+1): 
            print("*" , end="") 
        print("")
pyramid(num)
