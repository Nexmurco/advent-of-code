import sys

ops = []
cond = {}

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
 for input in input_lines:
  line = input.rstrip().split(" ")
  if len(line) > 5:
   sign = 1
   if line[7] == ">":
    sign *= -1
   cond[len(ops)] = (sign, int(line[8]))
  if "acc" in line[2]:
   ops.append((1, int(line[4])))
  else:
   ops.append((-1,int(line[2])))

vals = []
vals.append(2026)

for i in range(len(ops)-1, -1, -1):
 print(len(vals))
 print(str(i) + " | " + str(len(ops)))
 newvals={}
 op=ops[i]
 for v in vals:
  vnew=op[0]*(v-op[1])
  if i in cond:
   c = cond[i]
   if c[0]*vnew < c[0]*c[1]:
    newvals[vnew] = 0
   if c[0]*v >= c[0]*c[1]:
    newvals[v]=0
  else:
   newvals[vnew]= 0
 vals = newvals.keys()

print(len(vals))
