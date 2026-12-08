import numpy as np
import math

# Read input
f = open("day6.txt")
connections = f.readlines()
connections = [conn.removesuffix("\n") for conn in connections]
# Reformat into jagged array
G = {conn.split("-")[0]: conn.split("-")[1].split(",") for conn in connections}

# Algorithm for Part 1: Identify nodes belonging to edges as those that have 
# three connections. The center node will be the only node that has 4 walks 
# of length (sqrt(N)-1)/2 between itself and any of these edge nodes, where N 
# is the number of vertices. Therefore, construct an adjacency matrix for all
# vertices, and raise it to the power (sqrt(N)-1)/2, denoted A*. Then, 
# determine the index i in V such that sum(A*[i])=4.

# Determine number of vertices (values are non-contiguous)
indices = {int(v) for v in G.keys()} | {int(v) for l in G.values() for v in l}
N = len(indices)

# Indices are non-contiguous, so re-index
index_map = {v:i for i, v in enumerate(sorted(list(indices)))}
index_map_inv = {i:v for i, v in enumerate(sorted(list(indices)))}

# Build adjacency matrix
A = np.zeros((N, N))
for a_str, b_list_str in G.items():
    a = int(a_str)
    for b in [int(b_str) for b_str in b_list_str]:
        A[index_map[a], index_map[b]] = 1
        A[index_map[b], index_map[a]] = 1

# Classify edge vertices
edge_verts = np.where(A.sum(axis=1)==3)[0]

# Calculate number of walks between (i,j) of length (sqrt(N) - 1) / 2
A_star = np.linalg.matrix_power(A, math.floor((math.sqrt(N) - 1) / 2))

# Find the middle vertex
n_walks = A_star[:, edge_verts].sum(axis=1)  # Sum over rows
middle = np.where(n_walks == 4)[0]

# Map middle back to original 
middle_original_idx = index_map_inv[int(middle)]

print("---PART 1---")
print(middle_original_idx)
