# Question Bank Q 27: Character frequency in a string using a dictionary
text = input("Enter a string: ")
freq = {}
for ch in text:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)
