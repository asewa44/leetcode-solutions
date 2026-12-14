def is_palindrome(x):
    if x < 0:
        return False
    return str(x)[::-1] == str(x)


print(is_palindrome(121))
print(is_palindrome(-121))