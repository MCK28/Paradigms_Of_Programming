stop = int(input("Please enter an integer between 1 and 20: "))
for i in range(1, 21):
    if i == stop:
        break
    print(i)
print("--end--")
