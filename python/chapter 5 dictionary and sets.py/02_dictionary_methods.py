marks = {
    "Rohan": 100,
    "Mohan": 57,
    "Sohan": 23,
    0: "Rohan"
}

print(marks.items())
# Output
# dict_items([('Rohan', 100), ('Mohan', 57), ('Sohan', 23), (0, 'Rohan')])

print(marks.keys())  # output dict_keys(['Rohan', 'Mohan', 'Sohan', 0])

print(marks.values()) # output dict_values([100, 57, 23, 'Rohan'])

marks.update({"Rohan": 96, "Renuka": 100})
print(marks) # output {'Rohan': 96, 'Mohan': 57, 'Sohan': 23, 0: 'Rohan', 'Renuka': 100}

print(marks.get("shivika")) # output None
print(marks.get("Mohan")) # output 57

print(marks.get("Mohan2")) # output prints none
print(marks["Mohan2"]) # output returns an error
