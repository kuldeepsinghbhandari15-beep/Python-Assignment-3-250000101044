# Question 23
s1 = 'Single quoted string'
s2 = "Double quoted string"
s3 = "It's easy to use quotes inside the other kind"
s4 = 'He said "Python is fun"'
s5 = """Triple double quotes
can span
multiple lines."""
s6 = '''Triple single quotes
also span multiple lines.'''
for s in (s1, s2, s3, s4, s5, s6):
    print(s)
    print("-" * 30)
