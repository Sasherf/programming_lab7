def recursive_sum():
    n = int(input())
    if n == 0:
        return 0
    else:
        return n + recursive_sum()

print("Enter numbers: ")
result = recursive_sum()
print(result)