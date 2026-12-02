#1. Travel Expense Splitter!
print("Welcome to the Travel Expense Splitter!")
hotel = int(input("Enter hotel expense?:"))
food = int(input("Enter food expense?:"))
petrol = int(input("Enter petrol expense?:"))
activity = int(input("Enter activity expense?:"))
sharing = int(input("How many people are sharing?:"))
total_expensive = hotel+food+ petrol+activity
share_amount = total_expensive/sharing
print(f"Total trip expenses: {total_expensive}\nEach person should pay: {share_amount}")

#2. Restaurant Bill Splitter!
print("Welcome to the Restaurant Bill Splitter")
bill = float(input("Enter your restaurant bill: "))
service = float(input("Enter service charge percentage: "))
gst = float(input("Enter GST percentage: "))
people = int(input("How many people are sharing? "))

service_charge = round((service/100 * bill),2)
gst_charge = round((gst/100 * bill),2)
total_bill = round((service_charge + gst_charge + bill),2)
sharing = round((total_bill / people),2)

print(f"Service charge: {service_charge}\nGST charge: {gst_charge}\ntotal bill amount: {total_bill}\nNo of sharing people: {people}\namount per person: {sharing}")
