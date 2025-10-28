def student_info(firstname, lastname, program='CS', level=4):
    print(firstname, lastname, 'is studying', program, 'and is at level ', level)


# student_info() is now defined with default values making the program and level arguments optional
student_info('Lizzy', 'Jones', 'Computing', 4)

print("")
# this works! why?
student_info('Sam', 'Adams')

print("")
# and this works too!
student_info('Sam', 'Adams', program='Computing')