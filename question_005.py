# Question 5
s = input("Enter a string: ")
cleaned = s.replace(" ", "").lower()
rev = ""
for ch in cleaned:
    rev = ch + rev
if cleaned == rev:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")
