## Name: Mehmet Cevdet Koldemir
## Student ID: 01396943
## Date: 30/09/2025

## This code takes inputs of 3 side lenghts and processes them by using the triangle inequality theorem to determine whether the 3 sides can form a triangle

# Ask the user to enter three lengths
length1 = float(input("enter the first length: "))
length2 = float(input("enter the second length: "))
length3 = float(input("enter the third length: "))

# Apply the triangle inequality theorem
if length1 + length2 > length3 and length2 + length3 > length1 and length1 + length3 > length2:
    print("These lines can form a triangle")
elif length1 + length2 == length3 or length2 + length3 == length1 or length1 + length3 == length2:
    print("A degenerate triangle is formed with these sides.")
else:
    print("These lines can't form a triangle")