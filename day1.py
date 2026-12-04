from collections import Counter

f = open("day1.txt")
lines = f.readlines()

# Algorithm for Part 1: Load numbers into a bag, get set of unique numbers,
# convert set to list, and sort list based on element frequency in bag.

# Parsing
lines = [int(l) for l in lines]
unique_lines = list(set(lines))

# Sort based on frequency (decreasing)
c = Counter(lines)
unique_lines.sort(key=lambda x: -c.get(x))

print("---PART 1---")
print(unique_lines[0] * unique_lines[1] * unique_lines[2])

# Algorithm for Part 2: Reverse the list obtained from Part 1.

print("---PART 2---")
unique_lines.reverse()
print(unique_lines[0] * unique_lines[1] * unique_lines[2])