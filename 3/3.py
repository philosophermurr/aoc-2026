import sys


filename = sys.argv[1]
with open(filename, "r", encoding="utf-8") as f:
    map = f.read().splitlines()

count = 0
for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] == "#":
            dist = 1
            while i + dist < len(map) and j + dist < len(map[i]):
                if map[i + dist][j] == "#" and map[i][j + dist] == "#" and map[i + dist][j + dist] == "#":
                    count += 1
                dist += 1
print(f"number of squares: {count}")