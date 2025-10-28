# function to reverae the integer
def int_reverse(num):
    return int(str(num)[::-1])

# function to check if the number givem matches the reverse of itself
def is_palindrome(num):
    if num == int_reverse(num):
        return True
    else:
        return False
print(is_palindrome(2345432))

