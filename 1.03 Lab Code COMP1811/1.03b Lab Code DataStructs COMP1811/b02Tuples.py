# creating tuples
t1 = ()                                    # Create an empty tuple
t2 = (1, 3, 5)                             # Create a tuple with three elements
print(t2)
t3 = tuple([2 * x for x in range(1, 5)])   # Create a tuple from a list
print(t3)
# Create a tuple from a string
# Each character in the string becomes an element in the tuple.
t4 = tuple("abac")                         # t4 is ['a', 'b', 'a', 'c']
print(t4)
