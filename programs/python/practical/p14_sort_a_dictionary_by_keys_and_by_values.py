# Program 14: Sort a dictionary by keys and by values
d = {"banana": 3, "apple": 5, "cherry": 1}
by_key = dict(sorted(d.items()))
by_value = dict(sorted(d.items(), key=lambda item: item[1]))
print("Sorted by keys:", by_key)
print("Sorted by values:", by_value)
