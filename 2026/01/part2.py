import sys

input_file = sys.argv[1]
lines = []
with open(input_file, "r") as input_lines:
    for input in input_lines:
        lines.append(int(input.rstrip()))

value_to_count = {}
for line in lines:
    if line not in value_to_count:
        value_to_count[line] = 0
    value_to_count[line] += 1

first = (0,98)
second = (0,99)
third = (0,100)
for k, v in value_to_count.items():
    if v < first[1]:
        third = second
        second = first
        first = (k, v)
    elif v < second[1]:
        third = second
        second = (k, v)
    elif v < third[1]:
        third = (k, v)

print(first, second, third)
print(first[0]*second[0]*third[0])