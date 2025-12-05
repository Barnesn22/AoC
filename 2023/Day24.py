from sympy import solve, symbols, Eq

def part_one(inp):
    ans = 0
    stones = []
    for line in inp:
        start, velo = line.split('@')
        sx, sy, sz = [int(i) for i in start.split(", ")]
        vx, vy, vz = [int(i) for i in velo.split(', ')]
        stones.append((sx,sy,sz,vx,vy,vz))
    
    for i in range(len(stones)):
        for j in range(i+1, len(stones)):
            x1, y1, z1, vx1, vy1, vz1 = stones[i]
            x2, y2, z2, vx2, vy2, vz2 = stones[j]
            slope1 = vy1 / vx1
            slope2 = vy2 / vx2
            if slope1 == slope2:
                if (x1,y1) == (x2,y2):
                    ans += 1
                continue
            x = (y1-y2-slope1*x1 + slope2*x2) / (slope2 - slope1)
            y = slope1*(x - x1) + y1
            t1 = (x - x1)/vx1
            t2 = (x - x2)/vx2
            if t1 < 0 or t2 < 0:
                continue

            if 200000000000000 <= x <= 400000000000000 and 200000000000000 <= y <= 400000000000000:
                ans += 1
            

    return ans

def part_two(inp):
    ans = 0
    # x, y, z, rx, ry, rz
    stones = []
    for line in inp[:3]:
        start, velo = line.split('@')
        sx, sy, sz = [int(i) for i in start.split(", ")]
        vx, vy, vz = [int(i) for i in velo.split(', ')]
        stones.append((sx,sy,sz,vx,vy,vz))
    rx, ry, rz, rvx, rvy, rvz, t1, t2, t3 = symbols('rx ry rz rvx rvy rvz t1 t2 t3')

    eq1 = Eq(rx + rvx*t1, stones[0][0] + stones[0][3]*t1)
    eq2 = Eq(ry + rvy*t1, stones[0][1] + stones[0][4]*t1)
    eq3 = Eq(rz + rvz*t1, stones[0][2] + stones[0][5]*t1)

    eq4 = Eq(rx + rvx*t2, stones[1][0] + stones[1][3]*t2)
    eq5 = Eq(ry + rvy*t2, stones[1][1] + stones[1][4]*t2)
    eq6 = Eq(rz + rvz*t2, stones[1][2] + stones[1][5]*t2)
    
    eq7 = Eq(rx + rvx*t3, stones[2][0] + stones[2][3]*t3)
    eq8 = Eq(ry + rvy*t3, stones[2][1] + stones[2][4]*t3)
    eq9 = Eq(rz + rvz*t3, stones[2][2] + stones[2][5]*t3)

    equations = [eq1, eq2, eq3, eq4, eq5, eq6, eq7, eq8, eq9]
    
    solved = solve(equations)
    ans = solved[0][rx] + solved[0][ry] + solved[0][rz]

    return ans

data = open('Day24input.txt').read().strip().splitlines()
print(part_one(data))
print(part_two(data))