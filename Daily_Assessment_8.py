'''
Question 1: Student Marks Validation System
Scenario: Create a program that accepts marks from a student and validates the input.

Requirements:
1. Ask the user to enter their name.
2. Ask them to enter marks out of 100.
3. Use try to convert marks into an integer.
4. If the user enters text instead of a number, handle ValueError.
5. Use raise ValueError if marks are below 0 or above 100.
6. Use else to display the result if everything is valid.
7. Display the grade:
   - 90–100: A Grade
   - 75–89: B Grade
   - 50–74: C Grade
   - Below 50: Fail
8. Use finally to display "Thank you for using the system!".
Expected output example:
Enter your name: Naveen
Enter your marks: 85

Student Name: Naveen
Marks: 85
Grade: B Grade
Validation successful!

Thank you for using the system!
'''

name = input("Enter your name:").capitalize()

try:
    marks = float(input("Enter your marks:"))
    
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")
except ValueError as error:
    print("validation error:",error)
else:
    if marks < 50:
        grade = "Fail"
    elif marks >= 50 and marks <= 74:
        grade = "C Grade"
    elif marks >= 75 and marks <= 89:
        grade = "B Grade"
    else:
        grade = "A Grade"
    print("\n")
    print(f"Student Name: {name}")
    print(f"Marks : {marks}")
    print(f"Grade: {grade}")
    print("Validation successful!")
    print("\n")
finally:
    print("Thank you for using the system!")

'''
Question 2: ATM Withdrawal Validation System
Scenario: Create a simple ATM withdrawal program.

Requirements:
1. Set the account balance to 5000.
2. Ask the user to enter the withdrawal amount.
3. Convert the input into an integer using try.
4. Handle invalid input using except ValueError.
5. Use raise ValueError if:
   - Withdrawal amount is less than or equal to 0.
   - Withdrawal amount is greater than the account balance.
6. Use else to:
   - Deduct the withdrawal amount.
   - Display the withdrawn amount.
   - Display the remaining balance.
7. Use finally to display "Thank you for using our ATM!".
Expected output example:
Enter withdrawal amount: 1500

Withdrawal successful!
Withdrawn amount: 1500
Remaining balance: 3500

Thank you for using our ATM!
'''

account_balance = 5000

try:
    withdrawal = float(input("Enter the withdrawal amount:"))
    if withdrawal <= 0 or withdrawal > account_balance:
        raise ValueError(f"\nWithdrawal amount must be between 1 and {account_balance}")
except  ValueError as error:
    print("validation error:",error)
else:
    deduct = account_balance - withdrawal
    print("\nWithdrawal successful!")
    print(f"Withdrawn amount: {withdrawal}")
    print(f"Remaining balance: {deduct}")
finally:
    print("\nThank you for using our ATM!")
