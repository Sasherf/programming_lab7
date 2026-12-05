# Function to generate Fibonacci sequence
def fib(n):
    """
    Return a list containing the first n Fibonacci numbers.
    The sequence is generated using the formula f(n) = f(n-1) + f(n-2).
    Input 'n' must be a non-negative integer.
    """
    if n <= 0:
        return []
    elif n == 0:
        return [0]
    elif n == 1:
        return [0, 1]
    else:
        fib_sequence = [1, 1]
        for i in range(2, n):
            next_fib = fib_sequence[i - 1] + fib_sequence[i - 2]
            fib_sequence.append(next_fib)
        return fib_sequence

# User inputs the number of Fibonacci numbers to generate
n = int(input("Enter the number: "))

# Use the fib function to generate and print the Fibonacci sequence as a space-separated string
result = fib(n)
print(' '.join(str(x) for x in result))