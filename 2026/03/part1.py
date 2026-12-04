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
        print()
        print(x,y)
        val = grid[y][x]
        if val == tree:
            #check for squares
            for i in range(1, min(h,w)-max(x,y)):
                d = grid[y+i][x]
                r = grid[y][x+i]
                dr = grid[y+i][x+i]
                if r==tree and d==tree and dr==tree:
                    squares += 1
        print(squares)
