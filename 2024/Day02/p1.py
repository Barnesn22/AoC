with open('input.txt') as f:
    lines = f.readlines()

ans = 0
for line in lines:
    report = [int(i) for i in line.strip().split()]
    diffs = []

    for a in range(len(report)-1):
        diffs.append(report[a] - report[a+1])

    if all([1 <= abs(i) <= 3 for i in diffs]):
        if all(i>0 for i in diffs):
            ans += 1
        elif all(i<0 for i in diffs):
            ans += 1

print(ans)