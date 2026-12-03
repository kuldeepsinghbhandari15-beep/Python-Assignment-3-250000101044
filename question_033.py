# Question 33
lst = [10, 20, 30, 40, 50]
print("Original list:", lst)
val = int(input("Enter the element to remove: "))
if val in lst:
    lst.remove(val)
    print("Updated list:", lst)
else:
    print("Element not found in list")
