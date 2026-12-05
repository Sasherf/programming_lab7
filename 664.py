def sort_string(s):
    return ''.join(sorted(s, key=str.lower))

s1 = input("Enter a string: ")
print(sort_string(s1))