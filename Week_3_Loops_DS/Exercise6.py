names = []
while True:
    name = input("Please enter a name or type 'END' to exit: ")
    if name != 'END':
        names.append(name)
    else:
        print(names)
        break

# Why can you not use a tuple for this?  Because a tuple is immutable.