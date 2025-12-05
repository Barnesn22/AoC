with open('03/input.txt') as f:
    lines = [i.strip() for i in f.readlines()]



res = 0
for line in lines:
    max_first, max_second = 0, 0
    first_digit = 0

    for i in range(len(line)-1):
        if int(line[i]) > max_first:
            max_first = int(line[i])
            first_digit = i
    
    for i in range(first_digit+1, len(line)):
        if int(line[i]) > max_second:
            max_second = int(line[i])
    
    jolt = max_first*10 + max_second
    res += jolt

print(res)
