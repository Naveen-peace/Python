'''
Question 1: Student Mark Management Using Functions Problem Statement:
Write a Python program using functions to manage student marks.
Requirements:
1. Create a function get_student_details() to get the student's name and marks.
2. Create a function calculate_average() to calculate the average of 3 subjects.
3. Create a function display_result() to display the student name, total, average and result.
4. If the average is greater than or equal to 40, display "Pass"; otherwise, display "Fail".

Sample Output:
Enter Student Name: Arun
Enter Python Mark: 85
Enter SQL Mark: 75
Enter Statistics Mark: 80 

Student Name: Arun
Total Marks: 240
Average: 80.0
Result: Pass 
'''

def get_student_details():
    student_name = input("Enter a name:").capitalize()
    mark_1 = int(input("Enter Python Mark:"))
    mark_2 = int(input("Enter SQL Mark:"))
    mark_3 = int(input("Enter Statistics Mark:")) 
    return student_name,mark_1,mark_2,mark_3
    

def calculate_average(mark_1,mark_2,mark_3):
    total = mark_1 + mark_2 + mark_3
    average = total/3
    return total,average
    
def display_result(student_name, total, average):
    
    if average >= 40:
        grade = "Pass"
    else:
        grade = "Fail"
        
    print(f"Student Name: {student_name}")
    print(f"Total Marks: {total}")
    print(f"Average: {average}")
    print(f"Result: {grade}")

student_name,mark_1,mark_2,mark_3 = get_student_details()
total,average = calculate_average(mark_1,mark_2,mark_3)
display_result(student_name, total, average)

'''
Question 2: Create and Read a File Problem Statement: 
Write a Python program to create a file named employee.txt and store employee details.
Requirements:
1. Create a function write_employee() to write employee details into the file.
2. Get employee ID, name and salary from the user.
3. Store the details in the file.
4. Create another function read_employee() to read and display the file contents.

Sample Output: 
Employee ID: 101
Employee Name: Priya Employee
Salary: 35000 Employee Details Saved Successfully!

Reading Employee Details:
Employee ID: 101
Employee Name: Priya
Employee Salary: 35000
'''

def write_employee(file_name):
    emp_id = int(input("Enter Employee ID:"))
    name = input("Enter Employee Name:")
    salary = int(input("Enter Employee Salary:"))
    with open(file_name,"w")as details:
        details.write(f"Employee ID: {emp_id}\n")
        details.write(f"Employee Name: {name.capitalize()}\n")
        details.write(f"Employee Salary: {salary}")
    print("Employee Details Saved Successfully!")

def read_employee(file_name):
    with open(file_name,"r")as data:
        result = data.read()
    print(f"Reading Employee Details:\n{result}")

write_employee(file_name = "employee.txt")
read_employee(file_name = "employee.txt")


'''
Question 3:
Append Data into a File Problem Statement:
Write a Python program to maintain customer details using file handling.


Requirements:
1. Create a function add_customer() to get customer details.
2. Store customer ID, customer name and phone number in customer.txt.
3. Use append mode (a) to add new customer details without deleting existing records.
4. Create a function display_customers() to display all customer records.

Sample Output: 

Enter Customer ID: 101 
Enter Customer Name: Rahul
Enter Phone Number: 9876543210
Customer Details Added Successfully!

Customer Records:
101, Rahul, 9876543210
102, Priya, 9876543211 '''

def add_customer(file_name):
    customer_id = int(input("Enter Customer ID:"))
    customer_name = input("Enter Customer name:")
    phone = int(input("Enter Phone Number:"))
    with open(file_name,"a")as cusdata:
        cusdata.write(f"\n{customer_id},")
        cusdata.write(f"{customer_name.capitalize()},")
        cusdata.write(f"{phone}")
    print("Customer Details Added Successfully!")
    
def display_customers(file_name):
    with open(file_name)as data:
        result = data.read()
    print(f"Customer Records:\n{result}")

add_customer(file_name = "customer.txt")
display_customers(file_name = "customer.txt")
