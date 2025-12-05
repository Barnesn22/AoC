with open('Day03\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

def partone():
    ans = 0
    for line in lines:
        l = line.split('mul(')
        for thing in l:
            try:
                sp = thing[:thing.index(')')].split(',')
                ans += int(sp[0])*int(sp[1])
            except:
                continue

    print(ans)

partone()