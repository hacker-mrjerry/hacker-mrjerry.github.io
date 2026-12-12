# Program 4: Pattern: A / A B / A B C / A B C D / A B C D E
letters = "ABCDE"
for i in range(5):
    print(" ".join(letters[:i + 1]))
