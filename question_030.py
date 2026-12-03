# Question 30
lst = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
even = odd = 0
for x in lst:
    if x % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even elements:", even)
print("Odd elements :", odd)
