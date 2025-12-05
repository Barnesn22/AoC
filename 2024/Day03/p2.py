with open('Day03\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

def partwo():
    ans = 0
    do = True
    for line in lines:
        for i in range(len(line)):
            if line[i:].startswith('do()'):
                do = True
            if line[i:].startswith("don't()"):
                do = False

            if line[i:].startswith('mul(') and do:
                try:
                    sp = line[i+4:line[i:].index(')')+i].split(',')
                    ans += int(sp[0])*int(sp[1])
                except:
                    continue
    print(ans)

partwo()