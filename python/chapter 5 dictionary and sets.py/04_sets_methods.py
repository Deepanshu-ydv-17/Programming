s = {1, 55, 32, 54, 5, 5, 5, "Rohan"}

print(s, type(s)) # output is {32, 1, 'Rohan', 5, 54, 55}

s.add(567)
print(s, type(s)) # output is {32, 1, 'Rohan', 5, 54, 55, 567}

s.remove(1)
print(s, type(s)) # output is {32, 'Rohan', 5, 54, 55, 567}