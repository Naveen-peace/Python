# Python Pizza Deliveries!
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? s, m or l: ")
pepperoni = input("Do you want pepperoni on your pizza? y or n: ")
extra_cheese = input("Do you want extra cheese? y or n: ")
bill =0


print("Welcome to Python Pizza Deliveries!")
if size == 's':
    bill+=15
elif size == 'm':
    bill+=20
elif size == 'l':
    bill+=25
else:
    print("you typed a wrong inputs.")

if pepperoni == "y":
    if size == "s":
     bill += 2
    else:
      bill += 3

if extra_cheese == "y":
   bill += 1

print(f"your final bill is : ${bill}")
