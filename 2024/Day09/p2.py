with open('Day09\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

ans = 0
drive = lines[0]

files = []
freespace = []
cur_index = 0
for i, num in enumerate(drive):
    if i % 2 == 0:
        files.append((cur_index, int(num)))
    else:
        freespace.append((cur_index, int(num)))
    
    cur_index += int(num)

new_files = [i for i in files]
for f in range(len(files)-1, -1, -1):
    file = files[f]
    for s, space in enumerate(freespace):
        if space[1] < file[1]:
            continue
        if space[0] > file[0]:
            break
        
        freespace[s] = (space[0] + file[1], space[1] - file[1])
        files[f] = (space[0], file[1])
        if freespace[s][1] == 0:
            freespace.pop(s)
        break

for ind, file in enumerate(files):
    for i in range(file[1]):
        add = ind*(file[0] + i)
        ans += add
        
print(ans)