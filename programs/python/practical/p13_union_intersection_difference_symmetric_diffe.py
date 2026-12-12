# Program 13: Union, intersection, difference, symmetric difference of sets
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("Union (method):", a.union(b))
print("Union (operator):", a | b)
print("Intersection (method):", a.intersection(b))
print("Intersection (operator):", a & b)
print("Difference (method):", a.difference(b))
print("Difference (operator):", a - b)
print("Sym difference (method):", a.symmetric_difference(b))
print("Sym difference (operator):", a ^ b)
