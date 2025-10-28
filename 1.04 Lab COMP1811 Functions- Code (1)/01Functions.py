def student_info(firstname, lastname, program, level):
    print(firstname, lastname, 'is studying', program, 'and is at level ', level)


# positional argument
# arguments must be passed in the order they were defined
print("Arguments are passed in the order the arguments were defined. The sentence makes sense.")
student_info('Paul', 'Smith', 'CS', 4)

print("")
# this does not make sense
print("But this does not make sense, because arguments were not passed in the correct order")
student_info(4, 'Smith', 'Paul', 'CS')

print("")
# keyword arguments
# Now this makes sense again, even though arguments are not passed in the correct order
# that is because keyword arguments are used, so order does not matter because the interpreter know what each argument is from the keyword
print("Now this makes sense again, because keyword arguments are used.")
student_info(level=4, lastname='Smith', firstname='Paul', program='CS')

print("")
# Positional and Keyword arguments
# You can use both types of arguments in any call, but positional arguments must come first
print("The first 2 arguments are passed as positional and the remainder are keyword arguments.")
student_info('Paul', 'Smith', level=4,   program='CS')

# The following give a syntax error why?
#student_info('Paul', level=4,   program='CS', 'Smith')


