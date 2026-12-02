import sys

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
    for input in input_lines:
        line = input.rstrip()


#shitty sort to maximize distances on color changes
colors = {}
colors["r"] = 0
colors["v"] = 0
colors["b"] = 0
colors["g"] = 0
colors["y"] = 0
colors["o"] = 0

for curr in line:
    colors[curr] += 1

new_string = []
for k, v in colors.items():
    for i in range(v):
        new_string.append(k)

#use part 1 alg with sorted list

prev = "r"

colors = {}
colors["r"] = 0
colors["o"] = 1
colors["y"] = 2
colors["g"] = 3
colors["b"] = 4
colors["v"] = 5

total = 0

for curr in new_string:
    dist = colors[curr] - colors[prev]
    prev = curr
    if dist <= 0:
        dist += 6
    total += dist

print(total)