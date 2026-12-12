# Question Bank Q 23: Words with more than two vowels
sentence = input("Enter a sentence: ")
for word in sentence.split():
    count = 0
    for ch in word.lower():
        if ch in "aeiou":
            count += 1
    if count > 2:
        print(word)
