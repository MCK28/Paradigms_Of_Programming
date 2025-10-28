## Name: Mehmet Cevdet Koldemir
## Student ID: 01396943
## Date: 30/09/2025
## this code will calculate the duration of filling a pool with seperate hoses each with different rates

green_hose_rate = 1 / 1.5 # the rate at which the green hose fills in one hour
red_hose_rate = 1 / 1.2   # the rate at which the red hose fills in one hour

combined_rate = green_hose_rate + red_hose_rate # total rate of both hoses

time_hours = 1 / combined_rate #how long it takes to fill with both hoses

print("It will take " + str(time_hours * 60) + " minutes to fill the pool using both hoses ") #converting the time into minutes and printing the result
