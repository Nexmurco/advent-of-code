import sys
import math

def add_edge(g, n1, n2, weight=1):
 if n1 not in g:
  g[n1] = {}
  g[n1][n1]=0
 if n2 not in g:
  g[n2] = {}
  g[n2][n2]=0
 g[n1][n2]=weight
 g[n2][n1]=weight



g0 = {}
g = {}

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
 for input in input_lines:
  kv = input.rstrip().split("-")
  k = kv[0]
  v = kv[1].split(",")
  print(k)
  print(v)
  print()
  for val in v:
   add_edge(g0, int(k), int(val))

print("nodes:")
print(len(g0))

print(g0)

keys = sorted(g0.keys())
for n1 in keys:
 g[n1] = {}
 for n2 in keys:
  if n2 not in g0[n1]:
   add_edge(g, n1, n2, math.inf)
  else:
   add_edge(g, n1, n2, g0[n1][n2])

#get min dist of each connection

#look at floyd-warshall
count=0
for i in keys:
 count +=1
 print("iteration: " + str(count) + "|" +str(len(g)))
 for n1 in keys:
  for n2 in keys:
   if g[n1][n2] > g[n1][i] + g[i][n2]:
    g[n1][n2]=g[n1][i]+g[i][n2]

#find min sum eccentricity node

maxes = {}
for n1 in keys:
 maxes[n1] = 0
 for n2 in keys:
  if n1 == n2:
   continue
  if g[n1][n2] > maxes[n1]:
   maxes[n1] = g[n1][n2]

min = math.inf
val = 0
for m in maxes:
 if maxes[m] < min:
  min = maxes[m]
  val = m
print(str(val) + ": " + str(min))
