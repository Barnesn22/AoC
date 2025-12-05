def part_one(inp):
    ans = 0
    d_map = {'R': (1, 0),
             'L': (-1, 0),
             'D': (0, 1),
             'U': (0, -1)}
    pos = (0, 0)
    loop = []
    loop.append(pos)
    loop_len = 0
    for line in inp:
        d, l, color = line.split()
        pos = (pos[0] + int(l)*d_map[d][0], pos[1] + int(l)*d_map[d][1])
        loop_len += int(l)
        loop.append(pos)

    area = 0
    for i in range(len(loop)-1):
        area += (loop[i][0] * loop[i+1][1] - loop[i+1][0] * loop[i][1])
    area /= 2
    ans += area - (loop_len//2) + 1 + loop_len

    return ans

def part_two(inp):
    ans = 0
    d_map = {0: (1,0),
             1: (0,1),
             2: (-1,0),
             3: (0,-1)}
    pos = (0,0)
    loop = [pos]
    loop_len = 0
    for line in inp:
        _, _, hexa = line.split()
        l = int(hexa[2:7], 16)
        d = int(hexa[7])
        pos = (pos[0] + l*d_map[d][0], pos[1] + l*d_map[d][1])
        loop_len += l
        loop.append(pos)

    area = 0
    for i in range(len(loop)-1):
        area += (loop[i][0] * loop[i+1][1] - loop[i+1][0] * loop[i][1])
    area /= 2
    ans = (area - (loop_len//2) + loop_len + 1)

    return ans

data = open('Day18input.txt').read().strip().splitlines()
print(part_one(data))
print(part_two(data))