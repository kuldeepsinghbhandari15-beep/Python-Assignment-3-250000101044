# Question 39
a = [1, 2, 3]
b = [4, 5, 6]
print("List 1:", a)
print("List 2:", b)
print("Merged using +     :", a + b)
c = a.copy()
c.extend(b)
print("Merged using extend:", c)
