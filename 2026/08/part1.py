import sys

p = []

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
 for input in input_lines:
  line = input.rstrip().split(": ")
  p.append(line[1])

p[1] = int(p[1])
p[2] = int(p[2])

print(p)

w = []
for c in p[0]:
 w.append(c)

iter = 1

while True:
 print(w)
 print()
 for i in range(iter+iter-2, iter-2, -1):
  print(i)
  w.append(w[i])
 if len(w) > p[1] + p[2] + 1:
  break
 iter += 1

str = ""
for i in range(p[1]-1, p[1]+p[2]-1):
 str += w[i]

print(str)
