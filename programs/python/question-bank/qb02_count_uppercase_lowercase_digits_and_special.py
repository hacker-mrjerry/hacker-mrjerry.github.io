# Question Bank Q 2: Count uppercase, lowercase, digits and special characters in a sentence
s = input("Enter a sentence: ")
upper = lower = digits = special = 0
for ch in s:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif not ch.isspace():
        special += 1
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special:", special)
