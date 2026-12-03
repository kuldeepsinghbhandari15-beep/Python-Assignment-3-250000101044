# Question 35
lst = [45, 12, 78, 23, 5, 90]
print("Original  :", lst)
asc = sorted(lst)
desc = sorted(lst, reverse=True)
print("Ascending :", asc)
print("Descending:", desc)
lst.sort()
print("After lst.sort():", lst)
lst.sort(reverse=True)
print("After lst.sort(reverse=True):", lst)
