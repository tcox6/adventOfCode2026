from collections import Counter

f = open("day1.txt")
lines = f.readlines()

# Parsing
lines = [int(l) for l in lines]
unique_lines = list(set(lines))

# Sort based on frequency (decreasing)
c = Counter(lines)
unique_lines.sort(key=lambda x: -c.get(x))

print("---PART 1---")
print(unique_lines[0] * unique_lines[1] * unique_lines[2])

print("---PART 2---")
unique_lines.reverse()
print(unique_lines[0] * unique_lines[1] * unique_lines[2])