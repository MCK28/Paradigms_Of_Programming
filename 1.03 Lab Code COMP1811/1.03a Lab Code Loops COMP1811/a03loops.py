i = 0
while i < 10:
    if int(input("(while loop) Enter an integer from 1 to 10: ")) % 2 == 0:
        break;
    print(i)
    i += 1
else:
    print('while loop ended, i =', i)

for i in range(10):
    if int(input("(for loop) Enter an integer from 1 to 10: ")) % 2 == 0:
        break;
    print(i)
else:
    print('for loop ended, i =', i)