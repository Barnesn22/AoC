from collections import defaultdict
start_nums = [6,3,15,13,1,0]
num_said = defaultdict(int)
said_nums = {}
prev = -1
for i in range(30000000):
    if i < len(start_nums):
        num = start_nums[i]
    elif prev not in said_nums:
        num = 0
    else:
        num = i - said_nums[prev]
    said_nums[prev] = i
    prev = num

print(prev)


    
