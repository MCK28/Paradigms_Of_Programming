# creating lists

list1 = list()                         # Create an empty list
list2 = list([2, 3, 4])                # Create a list with elements 2, 3, 4
list3 = list(["red", "green", "blue"]) # Create a list with strings
list4 = list(range(3, 6))              # Create a list with elements 3, 4, 5
list5 = list("abcd")                   # Create a list with characters a, b, c, d

print(list1)
print(list2)
print(list3)
print(list4)
print(list5)

#You can also create a list by using the following syntax, which is a little simpler:
list6 = [] # Same as list()
list7 = [2, 3, 4] # Same as list([2, 3, 4])
list8 = ["red", "green"] # Same as list(["red", "green"])

print(list6)
print(list7)
print(list8)

#A list can contain the elements of the same type or mixed types. For example, the following
#list is fine:
list9 = [2, "three", 4]
print(list9)