# Question 37
lst = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
unique = sorted(set(lst))
if len(unique) < 2:
    print("Not enough distinct elements")
else:
    print("Second largest:", unique[-2])
