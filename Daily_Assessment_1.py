''' 1. Problem Statement:

Create a Python program to manage student details and their marks using Strings, Lists, and Tuples.

Requirements:

Get the student's name using the input function.

Store the student's name as a string.

Get marks for 5 subjects from the user and store them in a list.

Calculate the total marks and average marks.

Find the highest and lowest marks.

Display all subject marks in ascending order.

Convert the marks list into a tuple.

Display the student name, total, average, highest mark, and lowest mark.'''

# 1.
student_name = input("Enter a Student name:")
mark = []

for std_mark in range(1,6):
    marks = float(input(f"Enter {std_mark} mark: "))
    mark.append(marks)

total_mark = sum(mark)
average = total_mark / 5
highest_mark = max(mark)
lowest_mark = min(mark)
mark.sort()
marks_asc_order = tuple(mark) 

print(f"student name is: {student_name.capitalize()}\nTotal mark: {total_mark}\nAverage mark: {average}\nHighest mark: {highest_mark}\nLowest_mark: {lowest_mark}\nMarks in Ascending Order: {marks_asc_order}")

'''2. Create a Python program to manage a shopping cart using Strings, Lists, and Tuples.

Requirements:

Get the customer's name using input.

Ask the user to enter 5 product names and store them in a list.

Display all product names.

Allow the user to add one more product.

Allow the user to remove a product from the list.

Check whether a particular product is available in the shopping cart.

Display the total number of products.

Convert the final product list into a tuple.

Display all products in uppercase.

Display the final shopping cart details.'''

# 2.
customer_name = input("Enter a Customer Name: ")
product_name=[]

for product in range(1,6):
    product =input(f"Enter a {product} Product Name:")
    product_name.append(product)

add_product = input(f"Enter a New Product: ")
product_name.append(add_product)
print(f"Your {add_product} product was Sucessfully Added")

remove_product = input(f"Enter a Product Name to Remove: ")
if remove_product in product_name:
    product_name.remove(remove_product)
    print(f"{remove_product} Product was Sucessfully Removed from Product List")
else:
    print(f"{remove_product} Product Not Found")

checking = input("Enter a Product to check it's available: ")  
if checking in product_name:
    print(f"{check_product} Product is in the list")
else:
    print("Product is not in the list")

total_num_product = len(product_name)
product_name = tuple(product_name)
upper_case = tuple(product.upper() for product in product_name)

print(f"Customer Name: {customer_name.capitalize}\nTotal Number of Products: {total_num_product}\nFinal product: {upper_case}")
