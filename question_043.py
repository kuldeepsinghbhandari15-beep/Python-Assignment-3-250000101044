# Question 43
lst = [10, 20, 30, 40, 50]
print("List:", lst)
x = int(input("Enter element to find: "))
if x in lst:
    print("Index of", x, ":", lst.index(x))
else:
    print("Element not found")
