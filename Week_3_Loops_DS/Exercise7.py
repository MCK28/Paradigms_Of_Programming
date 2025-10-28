
days = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")
print(days)
enter_day = input("Please enter one of the days shown: ")
index = days.index(enter_day)
print(index)
enter_number = int(input("Please enter a number from 1 - 7:"))
print(days[enter_number - 1])