from functools import cache
import numpy as np

with open('Day13\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

ans = 0
for i in range(0, len(lines), 4):
    A = lines[i].split(': X+')[1]
    ax = int(A.split(',')[0])
    ay = int(A.split('+')[1])
    A = (ax, ay)

    B = lines[i+1].split(': X+')[1]
    bx = int(B.split(',')[0])
    by = int(B.split('+')[1])
    
    B = (bx,by)

    sp = lines[i+2].split('=')
    prize = (int(sp[1].split(',')[0])+10000000000000, int(sp[-1])+10000000000000)

    
    solve_b = (A[1]*prize[0] - A[0]*prize[1]) / (A[1]*B[0] - A[0]*B[1])
    if (solve_b*10) % 10 != 0:
        continue
    solve_b = int(solve_b)
    solve_a = int((prize[1] - B[1]*solve_b) / A[1])
    if solve_b * B[0] + solve_a * A[0] != prize[0]:
        continue
    
    ans += 3*solve_a + solve_b
    

print(ans)