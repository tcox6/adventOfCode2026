from itertools import combinations

# Read input as 2D array
f = open("day3.txt")
lines = f.readlines()
grid = [list(l)[:-1] for l in lines]  # [:-1] removes new line deliminator
# Input should be NxN square
N = len(lines)

# Algorithm: For each line, find all pairs of trees.
# For each pair, calculate the x-axis distance between them, go to the
# row that is this distance ahead of the current row, and check whether
# there is a corresponding pair of points.
n = 0  # Let n be the number of squares
for y in range(N):
    row = grid[y]
    # Find positions of all trees in current row
    positions = []
    for x in range(N):
        if row[x] == '#':
            positions.append(x)
    # Get all combinations of tree positions
    combs = combinations(positions, 2)
    # Now check whether each combination of tree positions forms a square
    for top_edge in combs:
        # Get difference between x-position of trees
        diff = abs(top_edge[0] - top_edge[1])
        # Now check for corresponding bottom edge, with bounds checking
        if y + diff < N:
            n += grid[y + diff][top_edge[0]] == '#' \
                and grid[y + diff][top_edge[1]] == '#'

print("---PART 1---")
print(n)

# Algorithm for Part 2: Find all pairs of trees. For each pair, get the x
# and y distance between the two constituent trees. Using these distances,
# create a unique order-independent hash to represent the distance between
# the trees (candidate edge length). Now for each hash value, generate all 
# pairs of edges of corresponding length, representing candidate squares. 
# Check whether squares are valid, and increment counter if so. The 
# advantage of discretising by distance between trees is that it reduces the 
# search space, which would otherwise be too big.
hash = lambda x, y: int(min(x, y) * N + max(x, y))
# Get all pairs of trees
positions = [(x, y) for x in range(N) for y in range(N) if grid[y][x] == '#']
pairs = combinations(positions, 2)
# Add pairs to hashtable using custom 2D hash function
discretiser: dict[int,list] = dict()
for p in pairs:
    dx = abs(p[1][0] - p[0][0])
    dy = abs(p[1][1] - p[0][1])
    if hash(dx, dy) not in discretiser.keys():
        discretiser[hash(dx, dy)] = []
    discretiser[hash(dx, dy)].append(p)
# Iterate over each distance (key) in hashtable and get all pairs of square
# edges associated with each given distance.
n = 0
for dist, edges in discretiser.items():
    edge_pairs = combinations(edges, 2)
    # For each edge pair, check whether it is a valid square
    # That is, all points are unique, there exists four edge lengths whose hashed
    # values are the same as `dist`, and the diagonal lengths must be equal.
    for cs in edge_pairs:  # cs -> candidate_square
        # Note that e in cs is a tuple of (x,y) points, i.e., e=((x,y),(x,y))
        square_points = [cs[0][0], cs[0][1], cs[1][0], cs[1][1]]
        # Assert unique points by comparing cardinality of list to set
        if len(square_points) == len(set(square_points)):
            # Get hash of all edge lengths
            p_combs = combinations(square_points, 2)
            lengths = [hash(abs(p[1][0] - p[0][0]), abs(p[1][1] - p[0][1])) for p in p_combs]
            # Check that there exist four equal edge lengths
            # and two other diagonal edge lengths
            n += sum([1 if l == dist else 0 for l in lengths]) == 4 \
                 and len(set(lengths)) == 2
# Algorithm will double-count squares since consider both edge pairs
n //= 2
            
print("---PART 2---")
print(n)