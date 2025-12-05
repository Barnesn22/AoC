lines = open('05/input.txt').read().strip().split('\n')

def intersections(region1: tuple, region2: tuple):
    mins = (region1[0], region2[0])
    maxes = (region1[1], region2[1])

    if max(mins) <= min(maxes):
        return (min(mins), max(maxes))
    else:
        return False

fresh = set()
res = 0
for line in lines:
    if line == "":
        break

    y1, y2 = line.split('-')
    y = (int(y1), int(y2))
    fresh.add(y)

#print(fresh)
run = True
while run:
    inters = False
    for (x1, x2) in fresh:
        for (y1, y2) in fresh:
            if (x1, x2) == (y1, y2):
                continue

            inters = intersections((x1, x2), (y1, y2))
            if inters:
                fresh.remove((x1, x2))
                fresh.remove((y1, y2))
                fresh.add(inters)
                break
        if inters:
            break
    if not inters:
        run = False

for (x1, x2) in fresh:
    res += x2-x1 + 1

print(len(fresh))
print(res)

