from functools import cache
from sys import setrecursionlimit
setrecursionlimit(999999999)
with open('Day13\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

@cache
def fewest_tokens(node, end, A, B, cur_tokens):
    if node == end:
        return cur_tokens
    if node[0] > end[0] or node[1] > end[1]:
        return float('inf')
    
    use_a  = (node[0] + A[0], node[1] + A[1])
    use_b = (node[0] + B[0], node[1] + B[1])
    return min(fewest_tokens(use_a, end, A, B, cur_tokens+3), fewest_tokens(use_b, end, A, B, cur_tokens+1))
    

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
    prize = (int(sp[1].split(',')[0])*10000000000000, int(sp[-1])*10000000000000)
    
    fewest = fewest_tokens((0,0), prize, A, B, 0)
    if fewest != float('inf'):
        ans += fewest

print(ans)