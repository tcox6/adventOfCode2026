from collections import Counter

# Read input
f = open("day2.txt")
instructions = f.readline()

# Algorithm for Part 1: Since the marker sequence repeats, record the current position as an
# integer index in [0,5]. It is trivial to calculate the distance associated with moving from
# a particular index to another index. By keeping-track of previous instruction (maker), can
# easily compute the distance associated with moving to the next marker by considering the 
# index positions of the markers (stored in `pos_map`). Therefore, simply iterate over all
# instructions doing this.

# Map waypoint colours to sequence indices
sequence_string = "roygbv"
pos_map = {s:i for i, s in enumerate(sequence_string)}
N = len(sequence_string)

# Distance between two waypoint indices (directed)
dist = lambda prev, curr: (N - prev) + curr if curr <= prev else curr - prev

# Main algorithm.
d = 0       # Total distance travelled
prev_i = 0  # Previous position in sequence_string
for curr_marker in instructions:
    # Get distance associated with moving to next marker
    d += dist(prev_i, pos_map[curr_marker])
    # Update previous marker
    prev_i = pos_map[curr_marker]

print("---PART 1---")
print(d)

# Algorithm for Part 2: First use all red waypoints, then use waypoints in reverse order of 
# their appearance in sequence_string (i.e., use all reds, then oranges, and so on).
# Therefore, we only need to know the number of each colour in the instruction string.

d = 0
bag = Counter(instructions)
process_order = sequence_string[0] + sequence_string[1:][::-1]  # "rvbgyo"
prev_i = 0  # Previous position in sequence_string
for i, curr_marker in enumerate(process_order):
    # Distance for moving between homogeneous markers.
    # We make N jumps at the start because we start on red, but only (N-1) thereafter
    # because we need to account for the fact that we start on a heterogeneous colour.
    # Use `max(0, bag[curr_marker] - 1)` to account for cases with zero of current colour.
    d += N * bag[curr_marker] if i == 0 else N * max(0, bag[curr_marker] - 1)
    # Add-on the distance associated with moving to current marker
    if bag[curr_marker] > 0 and i > 0:
        d += dist(prev_i, pos_map[curr_marker])
        prev_i = pos_map[curr_marker]

print("---PART 2---")
print(d)
