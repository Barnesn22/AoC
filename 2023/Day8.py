from helper import *
from functools import lru_cache
from collections import defaultdict
from math import lcm


def part_one(inp):
    ans = 0
    instructions = inp[0]
    nodes = {}
    for line in inp[2:]:
        start, children = line.split(' = ')
        left, right = children.split(', ')
        left = left[1:]
        right = right[:-1]
        nodes[start] = (left, right)

    pattern = set()
    cur_node = 'AAA'
    i = 0
    while (cur_node, i) not in pattern:
        pattern.add((cur_node, i))
        if instructions[i] == 'L':
            cur_node = nodes[cur_node][0]
        else:
            cur_node = nodes[cur_node][1]

        i += 1
        i %= len(instructions)
        ans += 1
    print()
    return ans

def ext_euc(a,b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    
    return (old_s, old_t, old_r)

def bez(first_pattern, second_pattern):
    a, b = first_pattern
    c, d = second_pattern

    u, v, _  = ext_euc(b,d)
    solution = c * b * u + a * d * v
    solution %= lcm(b,d)

    return solution, lcm(b,d)

def solve(patterns):
    pattern = patterns[0]
    for p in patterns[1:]:
        pattern = bez(pattern, p)
    
    return ((pattern[0] - 1) % pattern[1]) + 1


def part_two(inp):
    ans = 0
    instructions = inp[0]
    nodes = {}
    start_nodes = []
    for line in inp[2:]:
        start, children = line.split(' = ')
        left, right = children.split(', ')
        left = left[1:]
        right = right[:-1]
        nodes[start] = (left, right)
        if start.endswith('A'):
            start_nodes.append(start)

    z_intervals = []
    loop_lengths = []
    for node in start_nodes:
        cur_node = node
        pattern = dict()
        i = 0
        x = 0
        while (cur_node, i) not in pattern:
            pattern[(cur_node, i)] = x
            x += 1
            if instructions[i] == 'L':
                cur_node = nodes[cur_node][0]
            else:
                cur_node = nodes[cur_node][1]
            i += 1
            i %= len(instructions)

            if cur_node.endswith('Z'):
                z_intervals.append(x)

        loop_lengths.append(len(pattern) - pattern[(cur_node, i)])

    patterns = list(zip(z_intervals, loop_lengths))
    ans = solve(patterns)

    return ans



data = open('Day8input.txt').read().strip().split('\n')
#print(part_one(data))
#print(part_two(data))