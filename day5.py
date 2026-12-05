from itertools import product
import re
import math

f = open("day5.txt")
instructions = f.readline().split(" ")  # List of instructions

def process_instruction(display: str, instruction):
    # Check which instruction
    if re.compile(r"\[\d+\]").match(instruction):  # [A]
        display = display + re.findall('\d+', instruction)[0] if display != "0" else re.findall('\d+', instruction)[0]
    elif re.compile(r"\[\*\d+\]").match(instruction):
        display = str(int(display) * int(re.findall('\d+', instruction)[0]))
    elif re.compile(r"\[/\d+\]").match(instruction):
        display = str(math.floor(int(display) / int(re.findall('\d+', instruction)[0])))
    elif re.compile(r"\[\d+->\d+\]").match(instruction):
        toReplace = re.findall('\d+', instruction)[0]
        replaceAs = re.findall('\d+', instruction)[1]
        display = display.replace(toReplace, replaceAs)
    elif re.compile(r"\[oct\]").match(instruction):
        display = str(oct(int(display))).replace("0o", "")
    elif re.compile(r"\[bksp\]").match(instruction):
        display = display[:-1] if len(display) > 1 else "0"
    return display if len(display) <= 4 else display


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