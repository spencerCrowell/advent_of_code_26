# part 1: find the distance a robot travels between waypoints
# part 2: maximize the distance travelled

from pathlib import Path
from collections import Counter

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
reverse_order = [waypoints[0]] + waypoints[:0:-1] # to use for reordering instructions

file_path = Path("input") / 'day2.txt'
with open(file_path, "r") as f:
    instructions = f.read()

# reorder instructions from "roygbv" into "rvbgyo"
def reorder_instructions(instructions):
    counts = Counter(instructions)
    return "".join(letter * counts[letter] for letter in reverse_order)

# go through instructions
def route_distance(instructions):
    distance_travelled = 0
    current_index = 0
    for target in instructions:
        waypoint_reached = False
        while not waypoint_reached:
            current_index += 1
            distance_travelled += 1
            if current_index == 6:
                current_index = 0
            if waypoints[current_index] == target:
                waypoint_reached = True
    # results
    print(distance_travelled)

best_instructions = reorder_instructions(instructions)

route_distance(instructions)      # part 1
route_distance(best_instructions) # part 2