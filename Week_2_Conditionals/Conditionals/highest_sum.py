## Name: Mehmet Cevdet Koldemir
## Student ID: 01396943
## Date: 30/09/2025

## This program asks the user to enter three numbers and then finds and displays the greatest among them.

# Ask the user to enter three numbers
num1 = int(input("enter the first number: "))
num2 = int(input("enter the second number: "))
num3 = int(input("enter the third number: "))
greatest_num = 0

# Use if-else statements to determine the greatest number
if num1 > num2:
    if num1 > num3:
        greatest_num = num1
    else:
        greatest_num = num3
elif num2 > num3:
    greatest_num = num2
else:
    greatest_num = num3

# Display the result
print("The gre6atest number is ", greatest_num)