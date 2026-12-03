# Question 32
lst = [1, 2, 3]
print("Original list:", lst)
for i in range(5):
    lst.append(int(input(f"Enter element {i + 1} to append: ")))
print("Updated list:", lst)
