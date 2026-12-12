# Program 25: Reverse each word, keep the word order
def reverse_each_word(sentence):
    words = sentence.split()
    new_words = [w[::-1] for w in words]
    return " ".join(new_words)

text = input("Enter a sentence: ")
print(reverse_each_word(text))
