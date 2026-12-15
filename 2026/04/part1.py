import sys

lines = []

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
  for input in input_lines:
    line = input.rstrip()
    lines.append(line)

total = 0
for l in lines:
  print(l)
  for m in range(1, len(l)+1):
    mods = {}
    pattern = True
    for i in range(len(l)):
      key = i%m
      if l[i] == "?":
        continue
      if key not in mods:
        mods[key] = l[i]
      if mods[key] != l[i]:
        pattern = False
        break
    print(mods)
    if pattern:
      print(m)
      total += m
      break

print(total)
