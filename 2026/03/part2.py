import sys

input_file = sys.argv[1]

grid = []

tree = "#"
ground = "."

with open(input_file, "r") as input_lines:
    for input in input_lines:
        line = input.rstrip()
        grid.append(line)

h = len(grid)
w = len(grid[0])

squares = 0
for y in range(h-1):
    for x in range(w-1):
        val = grid[y][x]
        n = 0
        if val == tree:
            for dy in range(1, h-y):
               if x+dy >= w:
                   continue
               for dx in range(0, x+1):
                   #check bounds
                   if y+dx+dy >= h:
                       break
                   a = grid[y+dy][x-dx]
                   b = grid[y+dx][x+dy]
                   c = grid[y+dx+dy][x+dy-dx]
                   if a==tree and b==tree and c==tree:
                       n+=1
        squares += n


print(squares)
