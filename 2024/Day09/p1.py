with open('Day09\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

ans = 0
file = lines[0]
i = 0
s = []
cur_index = 0

while i < len(file):
    if i % 2 == 0:
        s += [cur_index] * int(file[i])
        cur_index += 1
    else:
        s += ['.'] * int(file[i])
    i += 1

front = 0
back = len(s) - 1
        
while front < back:
    if s[front] != '.':
        front += 1
        continue
    
    if s[back] == '.':
        back -= 1
        continue

    s[front] = s[back]
    s[back] = '.'

i = 0
while s[i] != '.':
    ans += i*int(s[i])
    i += 1
print(ans)
