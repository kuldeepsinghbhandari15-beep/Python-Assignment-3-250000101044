# Question 49
t = (1, 2, 3, 4)
print("Original tuple:", t)
try:
    t[0] = 100
except TypeError as e:
    print("Error: tuples are immutable ->", e)
# Create a modified tuple using concatenation
modified = (100,) + t[1:]
print("Modified tuple (first element replaced):", modified)
print("Tuple with new element appended:", t + (5,))
