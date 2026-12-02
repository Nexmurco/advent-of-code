import sys

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
    for input in input_lines:
        line = input.rstrip()

prev = "r"

colors = {}
colors["r"] = 0
colors["o"] = 1
colors["y"] = 2
colors["g"] = 3
colors["b"] = 4
colors["v"] = 5

total = 0

for curr in line:
    dist = colors[curr] - colors[prev]
    prev = curr
    if dist <= 0:
        dist += 6
    total += dist

print(total)