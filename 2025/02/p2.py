with open('02/input.txt') as f:
    line = f.readline()

res = 0
ranges = line.split(",")

for r in ranges:
    ids = r.split('-')
    for id in range(int(ids[0]), int(ids[1])+1):
        idstring = str(id)

        for seq_len in range(1, len(idstring) // 2 + 1):
            if len(idstring) % seq_len != 0:
                continue
            seq = idstring[:seq_len]
            if seq * (len(idstring) // seq_len) == idstring:
                res += id
                break

print(res)