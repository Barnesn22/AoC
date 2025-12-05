from collections import defaultdict, deque
with open('Day06\input.txt') as f:
    G = []
    for line in f.readlines():
        G.append(line.strip())
    R = len(G)
    C = len(G[0])

for r in range(R):
    for c in range(C):
        if G[r][c] == "^":
            start = (r,c)

dirs = [(-1,0), (0, 1), (1, 0), (0, -1)]

ans = 0
for o_r in range(R):
    for o_c in range(C):
        r,c = start
        d = 0 # 0=up, 1=right, 2=down, 3=left
        SEEN = set()
        SEEN_RC = set()
        while True:
            if (r,c,d) in SEEN:
                ans += 1
                break
            SEEN.add((r,c,d))
            SEEN_RC.add((r,c))
            dr,dc = [(-1,0),(0,1),(1,0),(0,-1)][d]
            rr = r+dr
            cc = c+dc
            if not (0<=rr<R and 0<=cc<C):
                if G[o_r][o_c]=='#':
                    p1 = len(SEEN_RC)
                break
            if G[rr][cc]=='#' or rr==o_r and cc==o_c:
                d = (d+1)%4
            else:
                r = rr
                c = cc
print(ans)