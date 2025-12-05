with open('input.txt') as f:
    lines = f.readlines()

ans = 0
for line in lines:
    report = [int(i) for i in line.strip().split()]
    

    for i in range(len(report)):
        new_report = report[:i]+ report[i+1:]
        #print(new_report)
        diffs = []

        for a in range(len(new_report)-1):
            diffs.append(new_report[a] - new_report[a+1])
        if all([1 <= abs(i) <= 3 for i in diffs]):
            if all(i>0 for i in diffs) or all(i<0 for i in diffs):
                ans += 1
                #print(line)
                break

print(ans)