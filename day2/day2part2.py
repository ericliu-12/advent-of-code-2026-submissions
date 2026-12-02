from collections import Counter

with open("data.txt") as file:
    program = file.readline()
l = "roygbv"

c = Counter(program)
# print(c)
print(c["r"] * 6 + (c["v"] - 1) * 6 + 5 + (c["b"] - 1) * 6 + 5 + (c["g"] - 1) * 6 + 5 + (c["y"] - 1) * 6  + 5 + (c["o"] - 1) * 6 + 5)