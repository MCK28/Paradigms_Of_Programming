## While loop solution:
num = int(input("Enter a positive integer: "))
factorial = 1
i = 1
while i <= num:
    factorial *= i
    i += 1

print(f"The factorial of {num} is {factorial}")


## For loop solution:
num_1 = int(input("Enter a positive integer: "))
factorial_1 = 1
for i in range(1, num_1 + 1):
    factorial_1 *= i

print(f"The factorial of {num_1} is {factorial_1}")