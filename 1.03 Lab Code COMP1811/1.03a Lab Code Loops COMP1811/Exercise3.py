import random

randomNum = random.randint(1, 10)
# asks the user to guess until they are right.
correct_count = 0
while True:   # Get input from user and convert it to int
    inputNum = int(input("Guess a number: "))

    # if user enters '0', they exit the game.
    if inputNum == 0:
        if correct_count == 0:
            print("The correct number wasn't guessed at all.")
        else:
            print(f"Exiting game.. You guessed the number correct {correct_count} times.")
        break
    # Compare number user entered to that generate
    elif inputNum == randomNum:
        print("You guessed right! You win!!")
        correct_count += 1
        randomNum = random.randint(1, 10)
    elif inputNum > randomNum:
        print("You guessed too high! try again...")
    elif inputNum < randomNum:
        print("You guessed too low! try again...")




