''' 1. Employee Salary Management System
Concepts: Strings, Lists, Tuples, Loops, Conditions, Built-in Functions

Problem Statement:

Create a Python program to manage employee details and their monthly salaries.

Requirements:
1. Get the employee's name and store it as a string.
2. Get monthly salaries for 5 months and store them in a list.
3. Calculate the total salary and average salary.
4. Find the highest and lowest salary.
5. Display all salaries in descending order.
6. Count how many months the salary was above ₹20,000.
7. Ask the user to enter a salary amount and check whether it exists in the list.
8. Convert the salary list into a tuple.
9. Display the employee name in title case.
10. Display the final employee salary details.'''

#1
employee_name = input("Enter a employee's name: ")
monthly_salary = []
count = 0

for salary in range(0,5):
    salary = int(input(f"Enter a {salary + 1} Month Salary: "))
    monthly_salary.append(salary)
    count += 1 

total_salary = sum(monthly_salary)
average_salary = total_salary/count
highest_salary = max(monthly_salary)
lowest_salary = min(monthly_salary)

# count salary
count_salary = 0
for count in monthly_salary:
    if count > 20000:
        count_salary += 1


# check salary
check_salary = int(input("Enter a Monthly salary to Check: "))
if check_salary in monthly_salary:
    print(f"The Monthly Salary {check_salary} are exist")
else:
    print(f"The Monthly Salary {check_salary} doesn't exist")

#desending order
monthly_salary.sort(reverse=True)
convert_tuple = tuple(monthly_salary)
# title
print(f"Employee Name is: {employee_name.title()}")
#the final employee salary details
print(f"Monthly Salary List: {convert_tuple}")
print(f"Total Salary is: {total_salary}")
print(f"Average Salary is: {average_salary}")
print(f"Highest Salary is: {highest_salary}")
print(f"Lowest Salary is: {lowest_salary}")
print(f"Number of months with salary above 20000: {count_salary}")

'''2. Online Store Inventory Management System
Concepts: Strings, Lists, Tuples, Loops, Nested Conditions, List Methods

Problem Statement:

Create a Python program to manage products and their stock quantities in an online store.

Requirements:
1. Get the store name from the user.
2. Ask the user to enter 5 product names and store them in a list.
3. Display all available products.
4. Allow the user to add 2 new products.
5. Allow the user to remove a product.
6. Check whether a particular product is available.
7. Display the total number of products.
8. Check whether the total number of products is greater than 5.
9. Convert all product names into uppercase.
10. Convert the final product list into a tuple.
11. Display the final inventory details.'''

#2
store_name = input("Enter a Store Name: ")
store_product = []

for product in range(1,6):
    product = input(f"Enter a Product{product} name: ")
    store_product.append(product)
print(f"product: {store_product}")

#the user to add 2 new products.
for new_product in range(5,7):
    new_product = input(f"Enter a Product{new_product} name Add_ON: ")
    store_product.append(new_product)
    
#the user to remove a product.
remove_product = input("Enter a product name to remove: ")
if remove_product in store_product:
    store_product.remove(remove_product)
    print(f"{remove_product} product was Removed sucessfully!")
else:
    print(f"{remove_product} Product Not Found")

#Check whether a particular product is available.
check_product=input("Enter a product name to check: ")
if check_product not in store_product:
    print(f"Your {check_product} was not exist")
else:
    print(f"Your {check_product} was exist")

num_of_product = len(store_product)
#Check whether the total number of products is greater than 5.
if num_of_product > 5:
    print(f"Total Number of product is {num_of_product}")
else:
    print(f"Your Product Count is less than or equal to 5")

product_list = tuple(products.upper() for products in store_product)

print(f"Store Name: {store_name.title()}")
print(f"Final Product List: {product_list}")

'''3. Student Performance Analysis System
Concepts: Strings, Lists, Tuples, Loops, Conditions, List Methods, Aggregates

Problem Statement:

Create a Python program to analyse student marks and display their academic performance.

Requirements:
1. Get the student's name.
2. Get marks for 6 subjects and store them in a list.
3. Calculate the total and average marks.
4. Find the highest and lowest marks.
5. Display marks in ascending order.
6. Count how many subjects the student passed (pass mark is 35).
7. Check whether all subjects are passed.
8. Display the grade based on average marks:
   - 90 and above – A Grade
   - 75 to 89 – B Grade
   - 50 to 74 – C Grade
   - 35 to 49 – D Grade
   - Below 35 – Fail
9. Ask the user to enter a mark and check whether it is present in the list.
10. Convert the marks list into a tuple.
11. Display all student performance details.'''

# 1.
student_name = input("Enter a Student name:")
mark = []

for std_mark in range(1,7):
    marks = float(input(f"Enter Subject {std_mark} mark: "))

    #Validate marks
    while marks < 0 or marks > 100:
        print("Invalid Mark! Enter marks between 0 and 100.")
        marks = float(input(f"Enter Subject {std_mark} Mark Again: "))
    
    mark.append(marks)

total_mark = sum(mark)
average = total_mark / len(mark)
highest_mark = max(mark)
lowest_mark = min(mark)
mark.sort()
marks_asc_order = tuple(mark) 

count_marks = 0
for subject_marks in mark:
    if subject_marks >= 35:
        count_marks += 1

# Check whether all subjects are passed
if count_marks == 6:
    print("Student passed all subjects")
else:
    print("Student did not pass all subjects")

# Calculate grade
if average >= 90 and average <= 100:
    grade="your grade is A"
elif average < 90 and average >= 75:
    grade="your grade is B"
elif average < 75 and average >=50:
    grade="your grade is C"
elif average < 50 and average >=35:
    grade="your grade is D"
else:
    grade="your are Fail your grade is Low"
    
# Check whether a mark exists
check_mark = float(input("Enter a subject mark to check: "))

if check_mark not in mark:
    print(f"Your mark {check_mark} was not exist")
else:
    print(f"Your mark {check_mark} was exist")

print("\n---------- Student Performance Report ----------")
print(f"student name is: {student_name.capitalize()}\nTotal mark: {total_mark}\nAverage mark: {average}\nHighest mark: {highest_mark}\nLowest_mark: {lowest_mark}\nMarks in Ascending Order: {marks_asc_order}\nStudent passed in {count_marks} subjects\nFailed Subjects: {6 - count_marks}\nFinal Grade: {grade}")
