# Program 6: String of 10 characters: 5 same letters in a row?
s = input("Enter exactly 10 characters: ")
if len(s) != 10:
    print("Please enter exactly 10 characters")
else:
    found = False
    for i in range(len(s) - 4):
        if s[i] == s[i+1] == s[i+2] == s[i+3] == s[i+4]:
            found = True
            break
    print(found)
