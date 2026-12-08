# part 1: count how many times trees appear in 4 corners of a square
# part 2: count how many times a square appears in any rotation

from pathlib import Path
from itertools import combinations

# input
file_path = Path("input") / 'day3.txt'
with open(file_path, "r") as f:
    grid = [list(line.rstrip("\n")) for line in f]

grid_size = len(grid)

def count_squares(grid):
    hash_cells = set()
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell == "#":
                hash_cells.add((row_index, col_index))

    found = 0
    for (r1, c1), (r2, c2) in combinations(hash_cells, 2):
        dr = r2 - r1
        dc = c2 - c1

        # find the perpendicular cells and see if they are "#"
        for perp_r, perp_c in ((-dc, dr), (dc, -dr)):
            corner_3 = (r1 + perp_r, c1 + perp_c)
            corner_4 = (r2 + perp_r, c2 + perp_c)
            if corner_3 in hash_cells and corner_4 in hash_cells:
                found += 1

    return found // 4 # each square is found once per side

total_squares = count_squares(grid)
print(total_squares)