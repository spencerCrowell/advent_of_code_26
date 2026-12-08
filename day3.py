# part 1: count how many times trees appear in 4 corners of a square
# part 2: 

from pathlib import Path

# input
file_path = Path("input") / 'day3.txt'
with open(file_path, "r") as f:
    grid = [list(line.rstrip("\n")) for line in f]

grid_size = len(grid)

# traverse through grid
def go_through_forest(grid):
    total_squares = 0
    for row_index in range(grid_size):
        for col_index in range(grid_size):
            if grid[row_index][col_index] == "#":
                square_size = grid_size - max(row_index, col_index)
                subgrid = [r[col_index:col_index + square_size] for r in grid[row_index:row_index + square_size]]
                total_squares += count_squares(subgrid)
    print(total_squares)

# recursive method for counting squares
def count_squares(grid):
    square_size = len(grid)
    # base case
    if square_size < 2:
        return 0

    last = square_size - 1
    subgrid = [row[:last] for row in grid[:last]]
    
    # square found
    if grid[0][0] == grid[0][square_size-1] == grid[square_size-1][0] == grid[square_size-1][square_size-1] == "#":
        return 1 + count_squares(subgrid)
    # square not found
    return count_squares(subgrid)

go_through_forest(grid)