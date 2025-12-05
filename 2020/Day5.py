data = open('Day5input.txt').read().strip().splitlines()

ans = 0
for line in data:
    row = line[:7]
    col = line[7:]

    row = row.replace('F', '0').replace('B', '1')
    col = col.replace('R', '1').replace('L', '0')

    row = int(row, 2)
    col = int(col, 2)

    sid = row*8 + col
    ans = max(ans, sid)
print(ans)

ans = 0
ids = []
for line in data:
    row = line[:7]
    col = line[7:]

    row = row.replace('F', '0').replace('B', '1')
    col = col.replace('R', '1').replace('L', '0')

    row = int(row, 2)
    col = int(col, 2)

    sid = row*8 + col
    ids.append(sid)
ids = sorted(ids)
for i in range(len(ids)):
    if ids[i] + 1 != ids[i+1]:
        print(ids[i]+1)
        break