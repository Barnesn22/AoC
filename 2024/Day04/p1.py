
with open('Day04\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

R = len(lines[0])
C = len(lines)

ans = 0
for r in range(R):
    for c in range(C):
        for dr,dc in [(0,1), (0,-1), (1,0), (-1,0), (1,1), (-1,-1), (1,-1), (-1,1)]:
            if 0 <= 3*dr + r < R and 0 <= 3*dc + c < C:
                word = [lines[r+i*dr][c+i*dc] for i in range(4)]
                if ''.join(word) == "XMAS":
                    ans += 1

print(ans)