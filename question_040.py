# Question 40
a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 6, 7, 8, 9]
common = []
for x in a:
    if x in b and x not in common:
        common.append(x)
print("List 1:", a)
print("List 2:", b)
print("Common elements:", common)
