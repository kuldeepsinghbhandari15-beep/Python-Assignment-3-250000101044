# Question 28
lst = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
largest = smallest = lst[0]
for x in lst:
    if x > largest:
        largest = x
    if x < smallest:
        smallest = x
print("Largest :", largest)
print("Smallest:", smallest)
