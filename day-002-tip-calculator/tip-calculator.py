#My code trying it by myself
print('Welcome to the tip Calculator!')
bill = input("What is your bill?\n ")
tip = input("How much would you like to tip? 10%, 15%, 20%\n ")
split = input("How many people are splitting the bill?\n ")
final = (int(bill)*int(tip)/100)+int(bill)
split_final = int(final)//int(split)
print(f'With the bill being split {split} ways the total cost is ${split_final}.')

#Revised Code
print('Welcome to the tip Calculator!')
bill = float(input("What is your bill?\n$"))
tip = int(input("How much would you like to tip? 10, 15, 20\n"))
people = int(input("How many people are splitting the bill?\n"))
tip_as_percent = tip / 100
total_tip_amount = bill * tip_as_percent
total_bill = bill + total_tip_amount
bill_per_person = total_bill / people
final_amount = round(bill_per_person, 2)
print(f'With the bill being split {people} ways the total cost is ${bill_per_person:.2f}.')