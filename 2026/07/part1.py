import sys

class Node:
 def __init__(self, id, pos=None):
  self.id = id
  self.pos = pos
  self.parents =[]
  self.method=None

 def add_parent(self, p):
  self.parents.append(p)

nodes = {}

def operate(n, nodes):
 node= nodes[n]
 print(n, node.method, node.parents)
 if node.method=="a":
  return
 a=nodes[node.parents[0]].pos
 if node.method=="b":
  b= nodes[node.parents[1]].pos
  x=(b[0]+a[0])/2
  y=(b[1]+a[1])/2
  node.pos=(x,y)
 elif node.method=="t":
  b=node.offset
  node.pos=(a[0]+b[0],a[1]+b[1])

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
 for input in input_lines:
  line = input.strip()
  l = line.split(" ")
  id = l[0]
  if id not in nodes:
   n= Node(id)
  else:
   n=nodes[id]
  if "at" in line:
   p = l[3].split(",")
   n.pos=(int(p[0]),int(p[1]))
   n.method="a"
  elif "from" in line:
   n.add_parent(l[4])
   n.method="t"
   o = l[2].split(",")
   n.offset=(int(o[0]),int(o[1]))
  elif "between" in line:
   n.method="b"
   n.add_parent(l[3])
   n.add_parent(l[5])
  nodes[n.id]=n

currq=[]
q=[]
currq.append("SHOVEL")

while len(currq)>0:
 print(currq)
 nextq=[]
 for n in currq:
  ps = nodes[n].parents
  q.append(n)
  for p in ps:
   nextq.append(p)
 currq=nextq

q=list(reversed(q))
print(q)

for n in q:
 operate(n, nodes)

print(nodes["SHOVEL"].pos)
