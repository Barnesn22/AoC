lines = open('05/input.txt').read().strip().split('\n')

fresh = set()
res = 0
ranges = True
for line in lines:
    if line == "":
        ranges = False
        continue

    if ranges:
        start, end = line.split('-')
        fresh.add((int(start), int(end)))
    
    else:
        id = int(line)
        for start, end in fresh:
            if id >= start and id <= end:
                res += 1
                break

print(res)

