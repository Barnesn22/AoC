from helper import *
from functools import lru_cache

def part_one(inp):
    ans = 0
    i = 0
    for line in inp:
        record, second = line.split(' ')
        record = tuple(record)
        groups = [int(i) for i in second.split(',')]
        groups = tuple(groups)
        num_ways = resolve_line(record, groups, 0)
        ans += num_ways
        i += 1

    return ans

@lru_cache(maxsize=None)
def resolve_line(line, groups, group_num):
    if group_num == len(groups):
        return 0 if "#" in line else 1
    num_ways = 0
    length = groups[group_num]

    if length > len(line):
        return 0

    if all([c != '.' for c in line[0:length]]):
        if length == len(line) or line[length] != "#":
            num_ways += resolve_line(line[length+1:], groups, group_num + 1)

    if line[0] == "#":
        return num_ways
    else:
        num_ways += resolve_line(line[1:], groups, group_num)

    return num_ways

def part_two(inp):
    ans = 0
    i = 0
    for line in inp:
        record, second = line.split(' ')
        record = (record + '?')*5
        record = tuple(record[:-1])
        groups = [int(i) for i in second.split(',')]*5
        groups = tuple(groups)
        num_ways = resolve_line(record, groups, 0)
        ans += num_ways
        i += 1

    return ans

data = open('Day12input.txt').read().strip().split('\n')
print(part_one(data))
print(part_two(data))