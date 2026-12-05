def reverse_sort_string(s):
    return ''.join(sorted(s, key=str.lower, reverse=True))

s1 = input("Enter a string: ")
print(reverse_sort_string(s1))