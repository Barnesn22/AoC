

with open('02/input.txt') as f:
    line = f.readline()

res = 0
ranges = line.split(",")
for r in ranges:
    ids = r.split('-')
    for id in range(int(ids[0]), int(ids[1])+1):
        if len(str(id)) % 2 != 0:
            continue
        
        idstring = str(id)
        if idstring[:len(idstring)//2] == idstring[len(idstring)//2:]:
            print(id)
            res += id

print(res)