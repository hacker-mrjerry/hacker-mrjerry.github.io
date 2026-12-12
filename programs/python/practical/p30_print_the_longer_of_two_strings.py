# Program 30: Print the longer of two strings
def longer_string(s1, s2):
    if len(s1) > len(s2):
        print(s1)
    elif len(s2) > len(s1):
        print(s2)
    else:
        print(s1)
        print(s2)

a = input("First string: ")
b = input("Second string: ")
longer_string(a, b)
