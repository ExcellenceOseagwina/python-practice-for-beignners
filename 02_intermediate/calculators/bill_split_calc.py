# LESSON GUIDE: Enter a bill amount, a tip percentage, and the group size.
# input() returns text. float() converts money and percentages so decimals
# work; int() converts the group size to a whole number. A group size must be
# greater than zero because division by zero is undefined.

# Read each value with a prompt so it is clear which answer the program needs.
bill_amount = float(input("Enter the bill amount: "))
tip_percent = float(input("Enter the tip percentage: "))
number_of_people = int(input("Enter the number of people: "))

# A percentage is a fraction out of 100. For example, 10 percent becomes 0.10.
tip_amount = bill_amount * (tip_percent / 100)
total_amount = bill_amount + tip_amount

# Check the group size before dividing. This also rejects negative group sizes.
if number_of_people <= 0:
    print("The number of people must be greater than zero.")
else:
    # Divide the bill plus tip equally. / returns a number that may have decimals.
    amount_per_person = total_amount / number_of_people

    # An f-string inserts the calculated values between the braces.
    print(f"""
Bill Split Calculator
Bill: ${bill_amount:.2f}
Tip: ${tip_amount:.2f}
Total (including tip): ${total_amount:.2f}
Each person pays: ${amount_per_person:.2f}
""")
