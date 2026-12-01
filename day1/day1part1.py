from collections import Counter
import heapq
l = []
heap = []
with open("data.txt") as file:
    for line in file:
        l.append(int(line))

c = Counter(l)

for item, count in c.items():
    heapq.heappush(heap, (-count, item))

product = 1
for i in range(3):
    product *= heapq.heappop(heap)[1]
print(product)