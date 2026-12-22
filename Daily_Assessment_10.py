'''
Python Shopping Bill Generation Program

This program uses only the following Python concepts:
Conditional Statements – if, else
Loops – for loop
File Handling – open(), write(), close()
Exception Handling – try, except
Functions – without arguments (no parameters)

Program requirements:
Enter customer name.
Enter 5 shopping items.
Enter item price and quantity.
Calculate total bill.
Give 10% discount if the bill is ₹1,000 or above.
Save the bill into a text file.
Handle invalid inputs using exceptions.
'''

user = input("Enter your name:").capitalize()
product = []
price_quantity = []
final_bill = 0

try:
    for item in range(0,2):
        item = input(f"Enter a {item +1}Product name:")
        if item == "" or item.isdigit():
            raise ValueError("Product name must contain text.")
        product.append(item)
        
    for item_name in product:
        price = float(input(f"Enter a {item_name} price:"))
        quantity = int(input(f"Enter a {item_name} quantity:"))
        
        if price <= 0 or quantity <= 0:
            raise ValueError("Price and quantity must be greater than 0.")
        price_quantity.append([price,quantity])

    def bill():
        global final_bill
        print("\n---------- Bill ----------")
        print("Customer Name:", user)
        
        for i in range(len(price_quantity)):
            price = price_quantity[i][0]
            quantity = price_quantity[i][1]
            total_bill = price * quantity
            final_bill = total_bill + final_bill

            print(f"{product[i]}: ₹{price} x {quantity} = ₹{total_bill:.2f}")
        print(f"Total Bill: {final_bill:.2f}")
    bill()

    discount = 0
    
    if final_bill >= 1000:
        discount = (10/100)*final_bill
    final_amount = final_bill - discount

    print(f"Discount: ₹{discount:.2f}")
    print(f"Final Bill: ₹{final_amount:.2f}")

    with open("bill.txt", "w",encoding="utf-8") as file:
        file.write("---------- Shopping Bill ----------\n")
        file.write(f"Customer Name: {user}\n")

        for i in range(len(product)):
            price = price_quantity[i][0]
            quantity = price_quantity[i][1]
            total_bill = price * quantity
            
            file.write(f"{product[i]}: ₹{price} x {quantity} = ₹{total_bill:.2f}\n")
            
        file.write(f"Total Bill: ₹{final_bill:.2f}\n")
        file.write(f"Discount: ₹{discount:.2f}\n")
        file.write(f"Final Bill: ₹{final_amount:.2f}\n")

    print("\nBill saved successfully in bill.txt")
        
except ValueError as error:
    print("validation Error:",error)
except TypeError as typerror:
    print("Type Error:",typerror)
finally:
    print("Thank You for choosing Us!")

    
