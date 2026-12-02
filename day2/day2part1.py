with open("data.txt") as file:
    program = file.readline()
l = "roygbv"

i, total = 0, 0
for c in program:
    idx = l.find(c)
    # print(i, idx)
    if idx > i:
        total += idx - i
    elif idx < i:
        total += 6 - i + idx
    else:
        total += 6
    i = idx
    # print(total)
print(total)