print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

final_bill = tip / 100 * bill + bill
print("final_bill:", final_bill)

final_bill = final_bill / people
final_bill1 = round(final_bill, 2)
print(f"each person sould pay {final_bill1}")


