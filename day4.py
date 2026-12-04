f = open("day4.txt")
barcodes = f.readlines()
barcodes = [list(b)[:-1] for b in barcodes]

# Algorithm for Part 1: Try increasing instruction lengths, starting at length 1.
# For each instruction length, check whether it is valid by checking whether the 
# (i + n)th barcode colours are all the same.

def check_instruction_length_n_valid(barcode: list[str], n: int):
    '''n is number of instructions, barcode is list of characters'''
    same_colour = lambda c1, c2: c1 == c2 or c1 == '?' or c2 == "?"
    # Iterate over all colours in instruction
    for i in range(n):
        # Check that instruction can be repeated. That is, all (i + n)th colours
        # are homogeneous.
        colour = barcode[i]
        for j in range(i + n, len(barcode), n):
            if barcode[j] != "?" and colour == "?":
                colour = barcode[j]
            if not same_colour(colour, barcode[j]):
                return False
    return True

n = 0  # Total number of requisite instructions
for barcode in barcodes:
    # Iterate over all possible instruction sizes
    for i in range(1, len(barcode) + 1, 1):
        if check_instruction_length_n_valid(barcode, i):
            n += i
            break

print("---Part 1---")
print(n)

# Algorithm for Part 2: Same as Part 1, but now only need to consider a single
# barcode.

# Merge lines for Part 2
long_barcode = ''.join([''.join(b) for b in barcodes])

n = 0
long_barcode_list = list(long_barcode)
for i in range(1, len(long_barcode) + 1, 1):
    if check_instruction_length_n_valid(long_barcode_list, i):
        n = i
        break  # We have found smallest possible sequence

print("---Part 2---")
print(n)
