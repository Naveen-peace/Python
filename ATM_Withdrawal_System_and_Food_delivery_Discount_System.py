# Question1 Smart ATM Withdrawal System
PIN = 1234
account_balance = 10000
user = input("Enter your name:")
enter_pin = int(input(f"Hello {user} Enter your PIN:"))

if enter_pin == PIN:
    money_need = int(input("Enter withdrawal amount:"))

    if money_need <=0:
        print("You enter a Invalid Amount")
    elif money_need > account_balance:
        print(f"Insufficient Balance {user} your account balance is: {account_balance}")
    else:
        print("Withdrawal Successful!")
        print(f"remaining balance: {account_balance - money_need}")
else:
    print("Incorrect PIN")

# Question2 Smart Food Delivery Discount System 
food_order_amount = int(input("Enter order amount:"))
premium_member =input("Are you a premium member?:").lower()
if food_order_amount < 100:
    print("Minimum order amount is 100")
else:
    if premium_member == "yes":
         if food_order_amount >= 500:
            discount = 30
         elif food_order_amount >= 200:
             discount = 20
         else:
             discount = 10

         discount_amount = (discount/100) * food_order_amount
         final_bill = food_order_amount - discount_amount
         print(f"Original Amount: {food_order_amount}")
         print(f"discount: {discount_amount}")
         print(f"Final Bill: {final_bill}")   
        
    elif premium_member == "no":
         if food_order_amount >= 500:
            discount = 15
         else:
            discount = 0

         discount_amount = (discount/100) * food_order_amount
         final_bill = food_order_amount - discount_amount
         print(f"Original Amount: {food_order_amount}")
         print(f"discount: {discount_amount}")
         print(f"Final Bill: {final_bill}")   
        
    else:
       print("Invalid membership input")
