# Program 19: List of 1 to 20 and only the even numbers
numbers = [n for n in range(1, 21)]
evens = [n for n in numbers if n % 2 == 0]
print("All:", numbers)
print("Even:", evens)
