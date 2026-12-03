# Question 45
lst = [1, 2, 3]
print("Original:", lst)
lst.append(4)
print("append(4)       :", lst)
lst.append([5, 6])
print("append([5, 6])  :", lst)
lst = [1, 2, 3]
lst.extend([5, 6])
print("extend([5, 6])  :", lst)
lst.insert(1, 100)
print("insert(1, 100)  :", lst)
