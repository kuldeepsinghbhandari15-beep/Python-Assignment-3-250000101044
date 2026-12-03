# Question 20
name = "Asha"
age = 21
marks = 88.456
print("Using format(): My name is {} and I am {} years old.".format(name, age))
print("Using positions: {1} is {0} years old.".format(age, name))
print(f"Using f-string: My name is {name} and I am {age} years old.")
print(f"Marks (2 decimals): {marks:.2f}")
print("Marks (format, 1 decimal): {:.1f}".format(marks))
print(f"Right aligned: {name:>10}|  Left aligned: {name:<10}|")
