import sys
import math

def tri(n):
 return int(((n*n) + n)/2)

def inv_tri(n):
 return int(( math.sqrt((8*n)+1) -1)/2)

def reduce(pos, offset):
 n = inv_tri(pos-offset-1)+1
 pos0 = tri(n-1) + offset+1
 val0 = 2 * n - 1
 val = val0 - (pos - pos0)
 print(n, pos0, val0, val)
 if val > offset:
  val = reduce(val, offset)
 return val


p = []

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
 for input in input_lines:
  line = input.rstrip().split(": ")
  p.append(line[1])

string = p[0]
start = int(p[1])
length = int(p[2])

big_offset= 100_000_000_000_000

print(p)

output = ""
for i in range(length):
 index = reduce(big_offset+start+i, len(string))
 char = string[index-1]
 output += char
print(output)
