with open('03/input.txt') as f:
    lines = [i.strip() for i in f.readlines()]

res = 0
for line in lines:
    digits = [0 for _ in range(12)]
    inds = [0 for _ in range(12)]
    inds[-1] = -1

    for i in range(12):
        for j in range(inds[i-1]+1, len(line) - 11 + i):
            if int(line[j]) > digits[i]:
                digits[i] = int(line[j])
                inds[i] = j
    
    jolt = int(''.join([str(i) for i in digits]))
    res += jolt

print(res)
