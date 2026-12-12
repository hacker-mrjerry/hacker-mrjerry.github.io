# Question Bank Q 1: Shopping bill total and expensive products above 1000
prices = [1200, 450, 1500, 800]
names = ["TV", "Shoes", "Laptop", "Bag"]
print("Total bill:", sum(prices))
for i in range(len(prices)):
    if prices[i] > 1000:
        print("Expensive:", names[i], "at position", i + 1)
