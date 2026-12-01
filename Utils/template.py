import sys

input_file = sys.argv[1]
with open(input_file, "r") as input_lines:
    for input in input_lines:
        line = input.rstrip()