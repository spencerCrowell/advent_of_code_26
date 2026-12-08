# part 1: reproduce barcodes using the shortest instructions
# part 2: 

from pathlib import Path

# input
file_path = Path("input") / 'day4.txt'
with open(file_path, "r") as f:
    barcode = "".join(line.strip() for line in f)

def min_instructions(barcode):
    for period in range(1, len(barcode) + 1):
        if period_works(barcode, period):
            return period
    return len(barcode)

def period_works(barcode, period):
    for start in range(period):
        known_color = None
        for index in range(start, len(barcode), period):
            color = barcode[index]
            if color == "?":
                continue
            if known_color is None:
                known_color = color
            elif color != known_color:
                return False
    return True

print(min_instructions(barcode))