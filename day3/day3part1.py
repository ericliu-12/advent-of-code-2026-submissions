board = []

with open("data.txt") as file:
    for line in file:
        board.append(list(line.strip()))

rows, cols = len(board), len(board[0])
# print(rows, cols)

answer = 0
for i in range(1, min(rows, cols)):

    for j in range(rows):
        for k in range(cols):
            p1, p2, p3, p4 = [j, k], [j + i, k], [j, k + i], [j + i, k + i]
            l = [p1, p2, p3, p4]
            flag = False
            for x, y in l:
                if x >= rows or y >= cols:
                    flag = True
                    break
            if flag:
                continue
            for x, y in l:
                if board[x][y] != "#":
                    flag = True
                    break
            if flag:
                continue
            answer += 1
print(answer)