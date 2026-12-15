import re

f = open("day7.txt")
instructions_list = f.readlines()
instructions_list = [l.split("\n")[0] for l in instructions_list]

# Algorithm for Part 1: Starting at the 'SHOVEL is at instruction', recursively resolve
# unknown locations.

# Build map from location name to index in `instructions_list`
# Keys will include 'SHOVEL'
idx_map = dict()
for i, instruction in enumerate(instructions_list):
    idx_map[re.findall("[A-Z]+", instruction)[0]] = i

# Functions for checking type of instruction
is_at = lambda instruction: re.compile("[A-Z]+ is at [0-9]+,[0-9]+").match(instruction)
is_rel = lambda instruction: re.compile("[A-Z]+ is [-|\+][0-9]+,[-|\+][0-9]+ from [A-Z]+").match(instruction)
is_between = lambda instruction: re.compile("[A-Z]+ is between [A-Z]+ and [A-Z]+").match(instruction)
is_adjacent = lambda instruction: re.compile("[A-Z]+ is adjacent to [A-Z]+ and [A-Z]+").match(instruction)

def _get_coords_worker(idx, attempted_indices):
    # Check type of instruction, should never include 'SHOVEL'
    if is_at(instructions_list[idx]):
        coords = re.findall("[0-9]+", instructions_list[idx])  # Returns a list
        return [int(num) for num in coords]
    elif is_rel(instructions_list[idx]):
        coordsB = get_coords(re.findall("[A-Z]+", instructions_list[idx])[1], attempted_indices)  # First match will be current location
        return [
            coordsB[0] + int(re.findall("[-|\+][0-9]+", instructions_list[idx])[0]),
            coordsB[1] + int(re.findall("[-|\+][0-9]+", instructions_list[idx])[1])
        ]
    elif is_between(instructions_list[idx]):
        coordsA = get_coords(re.findall("[A-Z]+", instructions_list[idx])[1], attempted_indices)  # First match will be current location
        coordsB = get_coords(re.findall("[A-Z]+", instructions_list[idx])[2], attempted_indices)
        return [
            (coordsA[0] + coordsB[0]) // 2,
            (coordsA[1] + coordsB[1]) // 2
        ]
    elif is_adjacent(instructions_list[idx]):
        B = get_coords(re.findall("[A-Z]+", instructions_list[idx])[1], attempted_indices)  # First match will be current location
        C = get_coords(re.findall("[A-Z]+", instructions_list[idx])[2], attempted_indices)
        return [
            (2 * B[0] - C[0]),
            (2 * B[1] - C[1])
        ]

def get_coords(location, attempted_indices:dict[str,set]=dict()):
    global instructions_list, idx_map
    if location not in attempted_indices.keys():
        attempted_indices[location] = set()
    idx = idx_map[location]
    if type(idx) == int:  # Part 1
        return _get_coords_worker(idx, dict())
    else:
        for i in idx:
            if i not in attempted_indices[location]:
                attempted_indices[location].add(i)
                return _get_coords_worker(i, attempted_indices)
    
shovel_location = get_coords("SHOVEL")
print("---PART 1---")
print(shovel_location)

# Algorithm for Part 2: preprocess input to establish new relationships.

new_instructions = []
for i, instruction in enumerate(instructions_list):
    if is_rel(instruction):
        # Create new inverse instruction
        A, B = re.findall("[A-Z]+", instruction)
        x, y = [int(num) for num in re.findall("[-|\+][0-9]+", instruction)]
        new_instructions.append(f"{B} is {-x:+d},{-y:+d} from {A}")
    elif is_between(instruction):
        # Create new 'is adjacent' instruction
        A, B, C = re.findall("[A-Z]+", instruction)
        new_instructions.extend([
            f"{B} is adjacent to {A} and {C}",
            f"{C} is adjacent to {A} and {B}"
        ])
instructions_list.extend(new_instructions)
f = open("debug.txt", "w+")
f.writelines([ins + "\n" for ins in instructions_list])

# Recompute idx_map such that locations map to a list of indexes that could be of use
idx_map: dict[str,list] = dict()
for i, instruction in enumerate(instructions_list):
    A = re.findall("[A-Z]+", instruction)[0]
    if A not in idx_map.keys():
        idx_map[A] = [i]
    else:
        idx_map[A].append(i)

x_location = get_coords("X")
print("---PART 2---")
print(x_location)