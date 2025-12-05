from helper import *
from collections import deque, defaultdict
from math import lcm
highs = 0
lows = 0
buttons = 0
rx_hits = 0

def part_one(inp):
    global highs, lows, buttons, rx_hits
    ans = 0
    conjunctions = {}
    flip_flops = {}
    

    for line in inp:
        mod, dests = line.split(' -> ')
        if mod == "broadcaster":
            broadcast = dests.split(', ')
            continue

        if mod[0] == "%":
            flip_flops[mod[1:]] = [0] + dests.split(', ')
        else:
            conjunctions[mod[1:]] = [0] + dests.split(', ')

    for conj in conjunctions:
        memory = {}
        for flip in flip_flops:
            if conj in flip_flops[flip]:
                memory[flip] = 0
        for c in conjunctions:
            if conj in conjunctions[c]:
                memory[c] = 0
        conjunctions[conj][0] = memory
    
    prev = {}
    count = defaultdict(int)
    watch = ['jt', 'sx', 'kb', 'ks']
    thingy = 1
    num_thingies = 0

    for _ in range(13000):
        buttons += 1
        if buttons % 10000 == 0:
            print(buttons)
        lows += 1
        q = deque()
        for i in broadcast:
            q.appendleft(("broadcaster", i, 0))

        while q:
            fr, to, p = q.pop()
            for f, t, puls in pulse(fr, to, p, flip_flops, conjunctions):
                if puls == 0:
                    if t in prev and count[t]==2 and t in watch:
                        thingy = lcm(thingy, buttons - prev[t])
                        num_thingies += 1
                    prev[t] = buttons
                    count[t] += 1
                if num_thingies == len(watch):
                    return thingy
                q.appendleft((f, t, puls))

    return 'fuck'

def pulse(frm, module, puls, flip_flops, conjunctions):
    global highs, lows, buttons, rx_hits
    if puls == 1:
        highs += 1
    else:
        lows += 1
    if module == 'rx':
        rx_hits += 1
    
    res = []
    if module in flip_flops:
        state = flip_flops[module][0]
        if puls == 1:
            return res
        for mod in flip_flops[module][1:]:
            new_pulse = 1 if state == 0 else 0
            res.append((module, mod, new_pulse))

        flip_flops[module][0] = 0 if state == 1 else 1
    elif module in conjunctions:
        conjunctions[module][0][frm] = puls
        if all(thing == 1 for thing in conjunctions[module][0].values()):
            new_pulse = 0
        else:
            new_pulse = 1

        for mod in conjunctions[module][1:]:
            res.append((module, mod, new_pulse))

    return res
        



def part_two(inp):
    ans = 0

    return ans

data = open('Day20input.txt').read().strip().splitlines()
print(part_one(data))
print(part_two(data))
# pv -> 2048
# bl -> 4096
# zh -> 4096, jt, sx, zh