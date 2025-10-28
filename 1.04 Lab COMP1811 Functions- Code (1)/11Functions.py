def get_user_info():
    user_name = input("Please enter your name: ")
    user_age = int(input("...and your age: "))
    data_info = (user_name, user_age)
    return data_info


def welcome_msg(user_name, user_age):
    if user_age <= 10:
        print("Hi", user_name)
    else:
        print("Hello", user_name)


name, age = get_user_info()
print(welcome_msg(name, age))
