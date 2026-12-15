import sys

def mult(x, a):
 return str( int(x) * int(a) )

def div(x, a):
 return str( int(int(x) / int(a)) )

def oct(x):
 d = int(x)
 if d< 8:
  return x
 pow = 1
 while pow <= d:
  pow *= 8
 pow /= 8
 o = ""
 while pow >= 1:
  div = int(d/pow)
  o += str(div)
  d -= (div * pow)
  pow /= 8
 return o

def operate(x, op):
 o = op[0]
 if o=="b":
  if len(x) <= 1:
   return "0"
  return x[:-1]
 elif o=="o":
  return oct(x)
 elif o=="r":
  return x.replace(op[1], op[2])
 elif o=="m":
  return mult(x, op[1])
 elif o=="d":
  return div(x, op[1])

 elif o=="a":
  if x == "0":
   return op[1]
  return x + op[1]

def search(vals, val, ops, depth, max_depth, path):
 for op in ops:
  np = []
  for p in path:
   np.append(p)
  np.append(op)
  v = operate(val, op)
  vals[v] = np
  if depth < max_depth:
   search(vals, v, ops, depth + 1, max_depth, np)


input_file = sys.argv[1]

ops = []

with open(input_file, "r") as input_lines:
 for input in input_lines:
  line = input.rstrip().split(" ")
  for l in line:
   l = l[1:-1]
   if "*" in l:
    val = l.replace("*", "")
    ops.append(("m", val))
   elif "/" in l:
    val = l.replace("/", "")
    ops.append(("d", val))
   elif "bksp" in l:
    ops.append(("b",))
   elif "oct" in l:
    ops.append(("o",))
   elif "->" in l:
    vals = l.split("->")
    ops.append(("r", vals[0], vals[1]))
   else:
    ops.append(("a", l))

vals = {}
val = "0"
vals[val] = 0

p = []
search(vals, val, ops, 1, 3, p)

sum = 0
for v in sorted(vals.keys()):
 print(v, vals[v])
 sum += int(v)

print()
print(sum)
