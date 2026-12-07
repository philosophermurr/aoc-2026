from collections import defaultdict
import heapq
import sys

import numpy as np

filename = sys.argv[1]
with open(filename, "r", encoding="utf-8") as f:
    nums = f.read().splitlines()
counts = defaultdict(int)
for n in nums:
    counts[n] += 1
heap = []
# top 3 numbers
# for n, c in counts.items():
#     heapq.heappush(heap, (c, n))
#     if len(heap) > 3:
#         heapq.heappop(heap)
# prod = 1
# while heap:
#     c, n = heapq.heappop(heap)
#     print(f"{n}: {c}")
#     prod *= int(n)
# print(f"product of top 3 nums: {prod}")
# bottom 3 numbers
for n, c in counts.items():
    heapq.heappush(heap, (c, n))
prod = 1
for i in range(3):
    c, n = heapq.heappop(heap)
    prod *= int(n)
print(f"product of bottom 3 nums: {prod}")