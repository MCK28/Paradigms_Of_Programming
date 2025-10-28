countPositive = 0
countNegative = 0
count = 0
total = 0

# Get number from user
num = int(input("Enter any -ve or -ve integer (0 will terminate the program): "))

while num != 0:
    if num > 0:
        countPositive += 1
    elif num < 0:
        countNegative += 1

    total += num
    count += 1
    # Get next number from user
    num = int(input("Enter another -ve or -ve integer (0 will terminate the program): "))

if count == 0:
    print("No numbers are entered except 0")
else:
    print("The number of positives is", countPositive)
    print("The number of negatives is", countNegative)
    print("The total is", total)
    print("The average is", total / count)