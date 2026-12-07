from collections import Counter
import sys

filename = sys.argv[1]
with open(filename, "r", encoding="utf-8") as f:
    input = f.read()

dist = 0
counts = Counter(input)
new_input = ""
colours = "roygbv"
pos = 0
best = 0
while len(new_input) < len(input):
    if colours[pos] == "r":
        best_colour = colours[best]
        while counts[best_colour] == 0:
            best -= 1
            if best < 0:
                best += len(colours)
            best_colour = colours[best]
        new_input += best_colour
        counts[best_colour] -= 1
for c in new_input:
    if colours[pos] == c: # the next waypoint would be 6 colours away
        dist += 6
    while colours[pos] != c:
        dist += 1
        pos += 1
        pos %= len(colours)
print(f"total distance: {dist}")