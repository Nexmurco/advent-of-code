import sys

ops = []
cond = {}

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
 for input in input_lines:
  line = input.rstrip().split(" ")
  if len(line) > 5:
   cond[len(ops)] = (line[7], line[8])
  if "acc" in line[2]:
   ops.append((1, line[4]))
  else:
   ops.append((-1,line[2]))

val = 2026

for i in range(len(ops)):
 if i in cond:
  comp = cond[i][0]
  if comp == "<":
   if val >= int(cond[i][1]):
    print("skip")
    continue
  elif comp == ">":
   if val <= int(cond[i][1]):
    print("skip")
    continue

 val *= int(ops[i][0])
 val += int(ops[i][1])
 print(ops[i])
 print(val)
