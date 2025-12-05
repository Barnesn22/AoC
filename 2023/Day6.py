from helper import *

def part_one(inp):
    ans = 1
    times = [int(x) for x in inp[0].split(':')[-1].split()]
    distances = [int(x) for x in inp[1].split(':')[-1].split()]

    for i in range(len(times)):
        time = times[i]
        distance = distances[i]
        ways_to_win = 0

        for hold_time in range(time):
            distance_traveled = hold_time * (time - hold_time)
            if distance_traveled > distance:
                ways_to_win += 1

        ans *= ways_to_win

    
    return ans

def part_two(inp):
    ans = 1
    times = [x for x in inp[0].split(':')[-1].split()]
    distances = [x for x in inp[1].split(':')[-1].split()]

    time = int(''.join(times))
    distance = int(''.join(distances))

    ways_to_win = 0
    for hold_time in range(time):
        distance_traveled = hold_time * (time - hold_time)
        if distance_traveled > distance:
            ways_to_win += 1

    ans *= ways_to_win
    return ans

data = open('Day6input.txt').read().strip().split('\n')
print(part_one(data))
print(part_two(data))