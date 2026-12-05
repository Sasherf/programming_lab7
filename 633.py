def create_tuple(n):
    result = []
    for i in range(1, n + 1):
        square = i * i
        result.append(square)
    return tuple(result)

n = int(input("Enter a number: "))
result = create_tuple(n)
print(result)