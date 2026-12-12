# Question Bank Q 16: Count uppercase, lowercase, digits and special characters in a string
def count_chars(text):
    upper = lower = digits = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif not ch.isspace():
            special += 1
    return upper, lower, digits, special

u, l, d, s = count_chars(input("Enter a string: "))
print("Uppercase:", u, "Lowercase:", l, "Digits:", d, "Special:", s)
