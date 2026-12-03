from collections import Counter

# Map waypoint colours to sequence positions
sequence_string = "roygbv"
pos_map = {s:i for i, s in enumerate(sequence_string)}
N = len(sequence_string)

# Read input
f = open("day2.txt")
instructions = f.readline()

# Distance between two waypoints
dist = lambda prev, curr: (N - prev) + curr if curr <= prev else curr - prev

d = 0       # Total distance travelled
prev_i = 0  # Previous position in sequence_string
for curr_marker in instructions:
    d += dist(prev_i, pos_map[curr_marker])
    prev_i = pos_map[curr_marker]

print("---PART 1---")
print(d)

# For second part, first use all red waypoints, then use waypoints in reverse order of their
# appearance in sequence_string.
d = 0
bag = Counter(instructions)
process_order = sequence_string[0] + sequence_string[1:][::-1]
prev_i = 0  # Previous position in sequence_string
for i, curr_marker in enumerate(process_order):
    d += N * bag[curr_marker] if i == 0 else N * max(0, bag[curr_marker] - 1)
    # Distance associated with moving to next marker
    if bag[curr_marker] > 0 and i > 0:
        d += dist(prev_i, pos_map[curr_marker])
        prev_i = pos_map[curr_marker]

print("---PART 2---")
print(d)
