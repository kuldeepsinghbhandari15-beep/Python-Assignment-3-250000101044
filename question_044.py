# Question 44
original = [1, 2, 3]
assigned = original          # direct assignment: same object
copied = original.copy()     # copy(): new object
original.append(99)
print("original:", original)
print("assigned (direct assignment):", assigned, "-> changed too")
print("copied   (copy())           :", copied, "-> unchanged")
print("original is assigned:", original is assigned)
print("original is copied  :", original is copied)
