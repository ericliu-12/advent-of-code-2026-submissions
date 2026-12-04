from collections import defaultdict

answer = 0
with open("data.txt") as file:
    for line in file:
        for i in range(1, len(line)):
            m = defaultdict(set)
            for j, num in enumerate(list(line.strip())):
                instruction_num = j % i
                m[instruction_num].add(num)
            flag = False
            for nums in m.values():
                if "?" not in nums:
                    if len(nums) > 1:
                        flag = True
                        break
                else:
                    if len(nums) > 2:
                        flag = True
                        break

            if flag:
                continue
            else:
                answer += i
                # print(i)
                break

print(answer)
