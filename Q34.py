def count_characters(s):
    upper = 0
    lower = 0

    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1

    return upper, lower

text = input("Enter a string: ")

u, l = count_characters(text)

print("Uppercase characters:", u)
print("Lowercase characters:", l)
