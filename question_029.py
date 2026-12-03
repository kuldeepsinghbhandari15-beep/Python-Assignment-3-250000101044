# Question 29
lst = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
total = sum(lst)
print("Sum    :", total)
print("Average:", total / len(lst))
