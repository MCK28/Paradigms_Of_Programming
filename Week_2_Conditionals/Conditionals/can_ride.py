## Name: Mehmet Cevdet Koldemir
## Student ID: 01396943
## Date: 30/09/2025

# Display the selection menu
print("Available rides:")
print("1. Carnival Carousel  |  Age: Min 5 yrs  |  Height: None")
print("2. Dodgems  |  Age: Min 12 yrs  |  Height: Min 1.3 m")
print("3. Pandemonium  |  Age: Min 16 yrs, Max 70 yrs  |  Height: Min 1.4 m, Max 2.0 m")
print("4. Phantom Ghost Zone  |  Age: Min 8 yrs  |  Height: None")
print("5. Scenic River Cruise  |  Age: None  |  Height: None")

# Collect the user's details
ride_no = int(input("\nEnter ride number: "))
age = int(input("enter your age: "))
height = float(input("enter your height: "))
go_nogo = False

# Details are checked with the ride's rules
if ride_no == 1 and age >= 5:
    go_nogo = True
elif ride_no == 2 and age >= 12 and height >= 1.3:
    go_nogo = True
elif ride_no == 3 and 70 >= age >= 16 and 2 >= height >= 1.4:
    go_nogo = True
elif ride_no == 4 and age >= 8:
    go_nogo = True
elif ride_no == 5:
    go_nogo = True

# Result is displayed
if go_nogo:
    print("You can go on this ride. Have fun.")
else:
    print("Sorry you cannot go on this ride.")