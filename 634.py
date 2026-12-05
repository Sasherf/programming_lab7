def square(num):
    """
    Return the square value of the input number.
    The input number must be integer.
    """
    return num ** 2

number = int(input())

print(square(number))
print(square.__doc__)