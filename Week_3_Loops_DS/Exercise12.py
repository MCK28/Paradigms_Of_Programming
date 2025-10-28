import random

user_list = input("enter a list of numbers: ")
num_list = []
for num in user_list.split():
    num_list.append(int(num))
print(f"The original list is {num_list}")

shuffle = len(num_list)
for i in range(shuffle):
    j = random.randint(0, shuffle - 1)
    num_list[i], num_list[j] = num_list[j], num_list[i]
print(f"The shuffled list is {num_list} ")
