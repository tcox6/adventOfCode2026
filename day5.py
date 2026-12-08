from itertools import product
import re
import math
import copy
import sys

f = open("day5.txt")
instructions = f.readline().split(" ")  # List of instructions

def process_instruction(display: str, instruction, char_limit=1e10):
    # Check which instruction
    new_display = copy.copy(display)
        # Check which instruction
    if re.compile(r"\[\d+\]").match(instruction):  # [A]
        new_display = display + re.findall('\d+', instruction)[0] if display != "0" else re.findall('\d+', instruction)[0]
    elif re.compile(r"\[\*\d+\]").match(instruction):
        new_display = str(int(display) * int(re.findall('\d+', instruction)[0]))
    elif re.compile(r"\[/\d+\]").match(instruction):
        new_display = str(math.floor(int(display) / int(re.findall('\d+', instruction)[0])))
    elif re.compile(r"\[\d+->\d+\]").match(instruction):
        toReplace = re.findall('\d+', instruction)[0]
        replaceAs = re.findall('\d+', instruction)[1]
        new_display = display.replace(toReplace, replaceAs)
    elif re.compile(r"\[oct\]").match(instruction):
        new_display = str(oct(int(display))).replace("0o", "")
    elif re.compile(r"\[bksp\]").match(instruction):
        new_display = display[:-1] if len(display) > 1 else "0"
    return new_display if len(new_display) <= char_limit else copy.copy(display)


numbers = set()
for i in range(3 + 1):
    combs = product(instructions, repeat=i)
    for comb in combs:
        current_display = "0"
        for instruction in comb:
            current_display = process_instruction(current_display, instruction)
        numbers.add(current_display)

print("---PART 1---")
print(sum([int(n) for n in numbers]))

# Algorithm for Part 2: Recursively apply all combinations of buttons, but maintain a
# lookup table to automatically terminate the search

numbers = set()
def build_solutions(display):
    for ins in instructions:
        new_display = process_instruction(display, ins, char_limit=4)
        if new_display not in numbers:
            numbers.add(new_display)
            build_solutions(new_display)

sys.setrecursionlimit(10**6)
build_solutions("0")

print("---PART 2---")
print(sum([int(n) for n in numbers]))