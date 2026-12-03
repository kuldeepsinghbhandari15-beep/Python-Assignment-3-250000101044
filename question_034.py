# Question 34
lst = [10, 20, 30, 40, 50]
print("Original list:", lst)
idx = int(input("Enter index to delete: "))
if -len(lst) <= idx < len(lst):
    removed = lst.pop(idx)
    print("Removed element:", removed)
    print("Updated list:", lst)
else:
    print("Invalid index")
