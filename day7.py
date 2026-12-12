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

def get_coords(location):
    global instructions_list, idx_map
    idx = idx_map[location]
    # Check type of instruction, should never include 'SHOVEL'
    if re.compile("[A-Z]+ is at [0-9]+,[0-9]+").match(instructions_list[idx]):
        coords = re.findall("[0-9]+", instructions_list[idx])  # Returns a list
        return [int(num) for num in coords]
    elif re.compile("[A-Z]+ is [-|\+][0-9]+,[-|\+][0-9]+ from [A-Z]+").match(instructions_list[idx]):
        coordsB = get_coords(re.findall("[A-Z]+", instructions_list[idx])[1])  # First match will be current location
        return [
            coordsB[0] + int(re.findall("[-|\+][0-9]+", instructions_list[idx])[0]),
            coordsB[1] + int(re.findall("[-|\+][0-9]+", instructions_list[idx])[1])
        ]
    elif re.compile("[A-Z]+ is between [A-Z]+ and [A-Z]+").match(instructions_list[idx]):
        coordsA = get_coords(re.findall("[A-Z]+", instructions_list[idx])[1])  # First match will be current location
        coordsB = get_coords(re.findall("[A-Z]+", instructions_list[idx])[2])
        return [
            (coordsA[0] + coordsB[0]) // 2,
            (coordsA[1] + coordsB[1]) // 2
        ]
    
shovel_location = get_coords("SHOVEL")
print("---PART 1---")
print(shovel_location)

# Algorithm for Part 2: Maintain a more complex set of relations.

x_location = get_coords("X")
print("---PART 2---")
print(x_location)