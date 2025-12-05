import re
from collections import deque
def part_one(inp):
    ans = 0
    workflows = {}
    i = 0
    objects = False
    for i in range(len(inp)):
        line = inp[i]
        if line == '':
            objects = True
            continue
        workflow, rest = line.split('{')
        workflows[workflow] = [x.split(':') for x in rest.replace('}', '').split(',')]
        
        if objects:
            obj = [int(x) for x in re.findall('\d+', line)]
            if evaluate('in', workflows, obj):
                ans += sum(obj)
    return ans

def evaluate(work, workflows, obj):
    x, m, a, s = obj
    if work == 'R':
        return False
    if work == 'A':
        return True
    
    for test in workflows[work]:
        if len(test) == 1:
            return evaluate(test[0], workflows, obj)
        else:
            expression, dest = test
            if eval(expression):
                return evaluate(dest, workflows, obj)
            
def part_two(inp):
    ans = 0
    ans = 0
    workflows = {}
    for line in inp:
        if line == '':
            break
        workflow, rest = line.split('{')
        workflows[workflow] = [x.split(':') for x in rest.replace('}', '').split(',')]

    q = deque()
    start = ((1,4000), (1,4000), (1,4000), (1,4000))
    q.appendleft(start)
    rating_map = {'x': 0,
                  'm': 1,
                  'a': 2,
                  's': 3}
        
    ans = evaluate2('in', workflows, start, rating_map)
    return ans

def evaluate2(work, workflows, obj, rating_map):
    if work == 'R':
        return 0
    if work == 'A':
        num_accepted = 1
        for r in obj:
            num_accepted *= (r[1] - r[0] + 1)
        return num_accepted
    num_ways = 0

    cur_obj = list(obj[:])
    for test in workflows[work]:
        if len(test) == 1:
            num_ways += evaluate2(test[0], workflows, tuple(cur_obj), rating_map)
        else:
            expression, dest = test

            if '<' in expression:
                rating, max_ = expression.split('<')
                max_ = int(max_)
                index = rating_map[rating]
                if cur_obj[index][0] >= max_ or cur_obj[index][1] < cur_obj[index][0]:
                    continue

                next_obj = cur_obj[:]
                next_obj[index] = (next_obj[index][0], min(next_obj[index][1], max_)-1)

                cur_obj[index] = (next_obj[index][1]+1, max(cur_obj[index][1], next_obj[index][1]))

                num_ways += evaluate2(dest, workflows, tuple(next_obj), rating_map)
            else:
                rating, min_ = expression.split('>')
                min_ = int(min_)
                index = rating_map[rating]
                if cur_obj[index][1] <= min_ or cur_obj[index][1] < cur_obj[index][0]:
                    continue

                next_obj = cur_obj[:]
                next_obj[index] = (max(min_+1, next_obj[index][0]), next_obj[index][1])

                cur_obj[index] = (cur_obj[index][0], max(min_, cur_obj[index][0]-1))

                num_ways += evaluate2(dest, workflows, tuple(next_obj), rating_map)
    
    return num_ways



data = open('Day19input.txt').read().strip().splitlines()
print(part_one(data))
print(part_two(data))
