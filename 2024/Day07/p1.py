with open('Day07\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

ans = 0

def eval_exp(numbers, goal, ops):
    res = numbers[0]
    for i in range(len(ops)):
        if ops[i] == '+':
            res += numbers[i+1]
        elif ops[i] == '*':
            res *= numbers[i+1]
        elif ops[i] == '||':
            res = int(str(res) + str(numbers[i+1]))

    return res == goal

def dfs(numbers, goal, ops, i):
    if i == len(ops):
        return eval_exp(numbers, goal, ops)
    nothing = [x for x in ops]
    mult = [x for x in ops]
    concat = [x for x in ops]
    mult[i] = '*'
    concat[i] = '||'
    return dfs(numbers, goal, mult, i+1) or dfs(numbers, goal, nothing, i+1) or dfs(numbers, goal, concat, i+1)

for line in lines:
    sp = line.split(': ')
    goal = int(sp[0])
    numbers = tuple([int(i) for i in sp[1].split()])
    ops = tuple(['+'for i in range(len(numbers)-1)])
    if dfs(numbers, goal, ops, 0):
        ans += goal

    

print(ans)