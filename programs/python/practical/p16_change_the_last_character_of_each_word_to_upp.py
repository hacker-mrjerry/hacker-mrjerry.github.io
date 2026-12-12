# Program 16: Change the last character of each word to uppercase
text = input("Enter a sentence: ")
words = text.split()
new_words = []
for word in words:
    new_word = word[:-1] + word[-1].upper()
    new_words.append(new_word)
print(" ".join(new_words))
