def get_user_info():
    user_name = input("Please enter your name: ")
    user_age = int(input("...and your age: "))
    data_info = (user_name, user_age)
    return data_info


name, age = get_user_info()
print("User name is:", name, "and their age is", age)
