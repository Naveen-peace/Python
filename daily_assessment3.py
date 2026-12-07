'''Task 1
 Library Book Management System

Problem Statement: Develop a simple Library Book Management System using Python strings, lists, tuples, while loops, for loops, and conditional statements.

Requirements:
1. Get the library member's name.
2. Create a list containing 5 book names.
3. Create another list containing the availability status of each book.
4. Display all available books using a for loop.
5. Use a while loop to allow members to borrow or return books continuously.
6. If the member enters an invalid book number, display an error message.
7. Use nested if conditions to check:
   - Whether the selected book exists.
   - Whether the book is available for borrowing.
8. Store borrowed book names in a separate list.
9. When a book is returned, remove it from the borrowed book list and update its availability.
10. Convert the final borrowed book list into a tuple.
11. Use a for loop to display all borrowed books.
12. Display the total number of borrowed books.'''

member = input("Enter a library member name: ")
book_names = [ "To Kill a Mockingbird","1984","The Great Gatsby","Pride and Prejudice","The Hobbit"]
book_available_status = ["Available", "Borrowed", "Available", "Available", "Borrowed"]

# 4. Display all available books using a for loop.
for i in range(len(book_names)):
    if book_available_status[i] == "Available":
        print(f"Available books : {book_names[i]}")

borrowed_books = [book_names[1],book_names[4]]
while True:
    choice = int(input("Enter book number enter 0 for exist: "))
    if choice == 0: # when we enter 0 it will stop the entire loop
        print("Thank You for Choosing us")
        break

    if choice >= 1 and choice <= 5:
        #list starts 0 to 4 choice starts 1 to 5 so choice - 1 : 1-1 = 0
        check = choice-1 
        
        # getting a input to check lib_memebers are return or borrow a books
        choice_two = input("Enter are u going (borrow or return) a book: ") 
         
        if choice_two == "borrow":
           if book_available_status[check] == "Available": 
               
               # it's modify the value in specfic position on book_available_status list
               book_available_status[check] = "Borrowed"
               
               # it's add borrowed books name in list name borrowed_books
               borrowed_books.append([book_names[check]])
               print(f"{book_names[check]} was borrowed sucessfully")
           else:
               print("Book is already borrowed")

        elif choice_two == "return":
            #if the return borrowed books are already in borrowed_books list it will check whether the name is already exist or not 
            if  book_names[check] in borrowed_books:
                
                # it's remove return books name in list name borrowed_books
                borrowed_books.remove(book_names[check]) 
                
                # it's modify the value in specfic position on book_available_status list
                book_available_status[check] ="Available"
                print(f"{book_names[check]} was return sucessfully")
            else:
                print("This book was not borrowed")
                
        #If the member enters an invalid choice other than borrow or return , display an error message.       
        else:
            print("Invalid choice! Enter borrow or return")

    #6. If the member enters an invalid book number, display an error message.
    else:
        print("You enter a invalid book number try again")

borrowed_books_tuple = tuple(borrowed_books)
print("--------------------------------------------------------")
print(f"Library member's name: {member.capitalize()}")
print(f"borrowed book list: {borrowed_books_tuple}")
print(f"Total Number of Borrowed Books: {len(borrowed_books_tuple)}")


'''Task 2
 Employee Attendance and Salary Management System

Problem Statement: Develop a simple Employee Attendance and Salary Management System using Python data types, strings, lists, tuples, while loops, for loops, and nested conditional statements.

Requirements:
1. Get the employee's name.
2. Create a list containing 5 working-day attendance records.
3. Store attendance status as:
   - P – Present
   - A – Absent
4. Use a for loop to display the attendance records.
5. Use a while loop to allow the user to update attendance records continuously.
6. If the user enters an invalid day number, display an error message.
7. Use nested if conditions to check:
   - Whether the selected day is valid.
   - Whether the attendance status is either P or A.
8. Store the employee's daily salary amount.
9. Calculate the total present days and absent days.
10. Convert the final attendance list into a tuple.
11. Use a for loop to display the complete attendance report.
12. Calculate the employee's final salary based on present days.
13. Display the employee's name, total working days, present days, absent days, and final salary.'''

emp_name = input("Enter a Name: ")
five_work_day = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
attendance_status = ['p','a','p','p','a']
daily_salary = [1000,1000,1000,1000,1000]
final_attendance = []

for i in range(len(five_work_day)):
    final_attendance.append([five_work_day[i], attendance_status[i]])
    print(f"{five_work_day[i]} : {attendance_status[i]}")

while True:
    choose = int(input("Enter a number: "))

    if choose == 0:
        print("Thank You Have a Great Day!")
        break
        
    if choose >=1 and choose <=5:
        check = choose -1
        choice = input("enter present(p) or abesent(a) to update for exist 0: ").lower()
            
        if choice == 'p':
            if attendance_status[check] == 'a':
                attendance_status[check] = 'p'
                final_attendance[check][1] = 'p'
                print(f"Attendance was updated sucessfully")
            else:
                print("Employee status is already Present(p)")
                    
        elif choice == 'a':
            if attendance_status[check] == 'p':
                attendance_status[check] = 'a'
                final_attendance[check][1] = 'a'
                print(f"Attendance was updated sucessfully")
            else:
                print("Employee status is already Abesent(a)")
                    
        else:
            print("Invalid input! Enter p or a")
                
    else:
        print("You have enter a wrong input it must be in 1 to 5 for exit 0")
        
# 9. Calculate the total present days and absent days.
present_days = 0  
absent_days = 0

for i in range(len(final_attendance)):
    if final_attendance[i][1] == 'p':
        present_days += 1
    else:
        absent_days += 1
        
# 10. Convert the final attendance list into a tuple.
final_attendance = tuple(tuple(t) for t in final_attendance)

# 11. Use a for loop to display the complete attendance report.
for i in range(len(final_attendance)):
    print(final_attendance[i])
    
# 12. Calculate the employee's final salary based on present days.
total_salary = 0
for i in range(len(final_attendance)):
    if final_attendance[i][1] == 'p':
        total_salary = total_salary + daily_salary[i]
        
# 13. Display the employee's name, total working days, present days, absent days, and final salary.
print("-------------------------------------")
print(f"Employee Name: {emp_name.capitalize()}")
print(f"Final Attendance: {final_attendance}")
print(f"total working days: {len(five_work_day)}")
print(f"Total Present Days: {present_days}")
print(f"Total Absent Days: {absent_days}")
print(f"Final Salary: {total_salary}")
