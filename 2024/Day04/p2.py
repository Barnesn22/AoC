with open('Day04\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

R = len(lines[0])
C = len(lines)

ans = 0
for r in range(1,R-1):
    for c in range(1, C-1):
        if lines[r][c] == "A":
            if all([lines[r+i*dr][c+i*dc] for i in range(-1,2)] in [['S','A','M'], ['M','A','S']] for dr, dc in [(1,1), (1,-1)]):
                ans += 1
                     
print(ans)