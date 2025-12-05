from collections import defaultdict
from time import time

t0 = time()

with open('Day11\input.txt') as f:
    lines = [line.strip() for line in f.readlines()]

stones = defaultdict(int)
for stone in lines[0].split():
    stones[int(stone)] = 1

for _ in range(75):
    new_stones = defaultdict(int)
    for stone in stones:
        if stone == 0:
            new_stones[1] += stones[stone]
        else:
            s = str(stone)
            num_digits = len(s)
            if num_digits % 2 == 0:
                new_stones[int(s[num_digits//2:])] += stones[stone]
                new_stones[int(s[:num_digits//2])] += stones[stone]
            
            else:
                new_stones[stone*2024] += stones[stone]
    
    
    stones = new_stones

print(time() - t0)