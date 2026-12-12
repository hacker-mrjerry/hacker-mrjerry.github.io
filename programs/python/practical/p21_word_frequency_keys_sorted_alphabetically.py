# Program 21: Word frequency, keys sorted alphabetically
text = input("Enter a text: ")
words = text.lower().split()
freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1
sorted_freq = dict(sorted(freq.items()))
print(sorted_freq)
