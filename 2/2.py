import sys

filename = sys.argv[1]
with open(filename, "r", encoding="utf-8") as f:
    input = f.read()

dist = 0
colours = "roygbv"
pos = 0
for c in input:
    if colours[pos] == c: # the next waypoint would be 6 colours away
        dist += 6
    while colours[pos] != c:
        dist += 1
        pos += 1
        pos %= len(colours)
print(f"total distance: {dist}")