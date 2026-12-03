# Question 38
lst = [1, 2, 2, 3, 4, 4, 5, 1, 6]
print("Original:", lst)
result = []
for x in lst:
    if x not in result:
        result.append(x)
print("Without duplicates:", result)
