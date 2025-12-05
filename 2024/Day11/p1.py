from collections import defaultdict
from math import log10, floor

with open('Day11\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

ans = 0
stones = [int(i) for i in lines[0].split()]
max_stone = 0
for _ in range(25):
    i = 0
    while i < len(stones):
        if stones[i] == 0:
            stones[i] = 1
            i += 1
            continue

        s = str(stones[i])
        num_digits = len(s)
        if num_digits % 2 == 0:
            stones.insert(i+1, int(s[num_digits//2:]))
            stones[i] = int(s[:num_digits//2])
            i += 2
        
        else:
            stones[i] *= 2024
            i += 1


print(max_stone)

print(len(stones))