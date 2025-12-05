from helper import *
from time import time

t1 = time()
def part_one(file):
    ans = 0
    with open(file) as f:
        for line in f:
            if line.strip() == '':
                break
            
            seeds = [int(x) for x in line.split('seeds: ')[-1].split()]
            
        maps = [[]]
        for line in f:
            if line.strip() == '':
                maps.append([])
                continue
            
            if not line[0].isdigit():
                continue

            maps[-1].append([int(x) for x in line.split()])

    min_loc = 9999999999999999999
    for seed in seeds:
        input = seed
        for map in maps:
            output = input
            found_range = False
            for line in map:
                difference = input - line[1]
                if 0 < difference < line[2]:
                    found_range = True
                    output = line[0] + difference
                    input = output
                    break
                
                if found_range:
                    break
        min_loc = min(output, min_loc)
    
    return min_loc

        


def part_two(file):

    with open(file) as f:
        for line in f:
            if line.strip() == '':
                break
            
            seed_pairs = [int(x) for x in line.split('seeds: ')[-1].split()]
            seed_starts = [x for i,x in enumerate(seed_pairs) if i % 2 == 0]
            seed_lengths = [x-1 for i,x in enumerate(seed_pairs) if i % 2 != 0]

            seeds = []
            for i in range(len(seed_starts)):
                seeds.append([seed_starts[i], seed_lengths[i]])
            
        maps = [[]]
        for line in f:
            if line.strip() == '':
                maps.append([])
                continue
            
            if not line[0].isdigit():
                continue

            maps[-1].append([int(x) for x in line.split()])

        for map in maps:
            for line in map:
                line[2] -=1

    loc_ranges = fuck_this(seeds, maps, 0)
    locs = [x[0] for x in loc_ranges]
    min_loc = min(loc_ranges, key=lambda x: x[0])
    return min_loc

def fuck_this(seed_ranges, maps, map_index):
    if map_index == len(maps):
        return seed_ranges
    
    else:
        map = maps[map_index]
        next_seeds = []
        for seed_range in seed_ranges:
            all_mapped = False
            num_mapped = 0
            unmapped = [seed_range]
            for line in map:
                min_of_max = min(seed_range[0] + seed_range[1], line[1] + line[2])
                max_of_min = max(seed_range[0], line[1])

                if min_of_max > max_of_min:
                    length_mapped = min_of_max - max_of_min
                    num_mapped += length_mapped
                else:
                    continue

                if seed_range[0] <= line[1] <= seed_range[0] + seed_range[1]:
                    next_seeds.append([line[0], length_mapped])
                    if line[1] + line[2] >= seed_range[0] + seed_range[1]:
                        for range in unmapped:
                            if range[0] <= line[1] <= range[1]:
                                unmapped.append([range[0], line[1]-range[0]])
                                unmapped.append([line[1] + line[2], range[1] - (line[1] + line[2])])
                                unmapped.remove(range)
                                break
                else:
                    next_seeds.append([line[0] + seed_range[0] - line[1], length_mapped])
                    for range in unmapped:
                        if line[1] + line[2] <= range[0] + range[1]:
                            unmapped.append([line[1] + line[2], range[1] - (line[1] + line[2])])
                            unmapped.remove(range)
                            break
                if num_mapped == seed_range[1]:
                    all_mapped = True
                    break

            if all_mapped:
                continue

            next_seeds += unmapped

        return fuck_this(next_seeds, maps, map_index + 1)

def brute_force(file):

    with open(file) as f:
        for line in f:
            if line.strip() == '':
                break
            
            seed_pairs = [int(x) for x in line.split('seeds: ')[-1].split()]
            seed_starts = [x for i,x in enumerate(seed_pairs) if i % 2 == 0]
            seed_lengths = [x-1 for i,x in enumerate(seed_pairs) if i % 2 != 0]

            seeds = []
            for i in range(len(seed_starts)):
                seeds.append([seed_starts[i], seed_lengths[i]])
            
        maps = [[]]
        for line in f:
            if line.strip() == '':
                maps.append([])
                continue
            
            if not line[0].isdigit():
                continue

            maps[-1].append([int(x) for x in line.split()])

    min_loc = 100000000000
    i = 0
    start_time = time()
    for r in seeds:
        for seed in range(r[0], r[0] + r[1] + 1):
            i += 1
            i %= 100000
            if i == 0:
                end_time = time()
                print('seed:', i, 'time:', end_time - start_time)
                start_time = end_time
            for map in maps:
                mapped = False
                for line in map:
                    if line[1] <= seed < line[1] + line[2]:
                        seed = line[0] + seed - line[1]
                        mapped = True
                        break
                if mapped:
                    continue
            
            min_loc = min(min_loc, seed)
    
    return min_loc

'''print(part_one('Day5input.txt'))
print(part_two('Day5input.txt'))'''

print(brute_force('Day5input.txt'))
print(time() - t1)