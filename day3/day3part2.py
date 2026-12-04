board = []

with open("data.txt") as file:
    for line in file:
        board.append(list(line.strip()))

rows, cols = len(board), len(board[0])
# print(rows, cols)

trees = set()
for i in range(rows):
    for j in range(cols):
        if board[i][j] == "#":
            trees.add((i, j))

answer = 0

for t1 in trees:
    for t2 in trees:
        if t1 == t2:
            continue
        else:
            dx, dy = t2[0] - t1[0], t2[1] - t1[1]
            t3, t4 = (t2[0] - dy, t2[1] + dx), (t1[0] - dy, t1[1] + dx)
            if (t3[0] < 0 or t3[1] < 0 or t4[0] < 0 or t4[1] < 0 or t3[0] >= rows or t4[0] >= rows or t3[1] >= cols or t4[1] >= cols):
                continue

            if (board[t3[0]][t3[1]] == "#" and board[t4[0]][t4[1]] == "#"):
                answer += 1

print(answer // 4)
