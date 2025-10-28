import Exercise6 as ex6

def display_palindrome(n, max_range):
    palindrome_counter = 0
    output = ""
    for i in range(2, max_range):
        if ex6.is_palindrome(i):
            output += f"{i:5}"
            palindrome_counter += 1
            if palindrome_counter % 10 == 0:
                output += "\n"
            if palindrome_counter == n:
                break
    print(output)
display_palindrome(5003, 5250)