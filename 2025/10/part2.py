from collections import deque
import math
import sys
input_file = sys.argv[1]

def operate(state, operation):
    new_state = state.copy()
    for position in operation:
        new_state[position] += 1
    return new_state
    

machines = {}

with open(input_file, "r") as input_lines:
    index = 0
    for line in input_lines:
        line = line.rstrip()

        machine = {}
        operations = []
        for element in line.split(" "):
            char_start = element[0]

            if char_start == "(":
                values = []
                for i in element[1:len(element)-1].split(","):
                    values.append(int(i))
                operations.append(values)
            elif char_start == "{":
                joltages = []
                for i in element[1:len(element)-1].split(","):
                    joltages.append(int(i))
                machine["final_state"] = joltages
        
        machine["operations"] = operations
        machines[index] = machine
        index += 1

#BFS search each operation
q = deque()

total = 0

#use states to hold state, and number of steps it took to get there
for key in machines:
    machine = machines[key]
    state_init = [0] * len(machine["final_state"])
    final_tuple = tuple(machine["final_state"])

    state = state_init.copy()

    best_depth = math.inf
    q.append((state, 0))

    states = {}
    print("starting " + str(key))

    while len(q) > 0:
        current_state, depth = q.popleft()
        print(current_state, depth)
        state_tuple = tuple(current_state)

        for index in range(len(state_tuple)):
            if state_tuple[index] > final_tuple[index]:
                continue

        if depth > best_depth:
            #we have already found a faster route, end this path
            continue

        if state_tuple in states and depth > states[state_tuple]:
            #this case means we already found a faster way to this state
            continue
        
        states[state_tuple] = depth

        if state_tuple == final_tuple:
            best_depth = depth
            #if we have reached the final state, end this path
            continue


        for operation in machine["operations"]:
            #perform each operation on the current state and continue the search
            q.append((operate(current_state, operation), depth + 1))

    print("best depth: " + str(best_depth))
    total += best_depth

print(total)    