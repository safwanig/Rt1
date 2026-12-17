"""
Section B: Accept comma-separated numbers from the console and
generate a list and a tuple which contain every number.

Sample input : 34,67,55,33,12,98
Sample output:
['34', '67', '55', '33', '12', '98']
('34', '67', '55', '33', '12', '98')
"""

# Read one line from the console (no prompt, so the output matches exactly)
values = input()

# split(",") breaks the string at each comma and returns a list
numbers_list = values.split(",")

# tuple() builds a tuple from the same items
numbers_tuple = tuple(numbers_list)

print(numbers_list)
print(numbers_tuple)
