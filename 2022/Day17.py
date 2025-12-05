def part_one(inp):
    ans = 0
    rocks = [set([(0,0), (1,0), (2,0), (3,0)]),
             set([(1,0), (0,1), (1,1), (2,1), (1,2)]),
             set([(0,0), (1,0), (2,0), (2,1), (2,2)]),
             set([(0,0), (0,1), (0,2), (0,3)]),
             set([(0,0), (0,1), (1,0), (1,1)])]
    
    instructions = inp[0]
    heights = [0 for i in range(7)]
    formation = set((i, 0) for i in range(7))
    r = 0
    rock = 0
    i = 0

    seen = {}
    while rock < 1000000000000:
        contour = [h - min(heights) for h in heights]
        key = tuple(contour + [r, i])
        if key in seen and rock < 50000000:
            index, old_heights = seen[key]
            loop_len = rock - index
            differences = [heights[i] - old_heights[i] for i in range(len(heights))]
            num_loops = (1000000000000 - rock) // loop_len
            heights = [heights[i] + differences[i] * num_loops for i in range(len(heights))]
            rock += loop_len * num_loops
            print(max(heights))

            extra = 1000000000000 - rock
            final_key = list(seen.keys())[index + extra]
            _, heights2 = seen[final_key]
            differences = [heights2[i] - old_heights[i] for i in range(len(heights))]
            heights = [heights[i] + differences[i] for i in range(len(heights))]
            return max(heights)
        
        seen[key] = (rock, heights[:])

        bot_left = (2, max(heights) + 4)
        rock_pos = set(add_t(pos, bot_left) for pos in rocks[r])

        move = (1,0) if instructions[i] == '>' else (-1,0)
        i = (i + 1) % len(instructions)
        next_pos = set([add_t(pos, move) for pos in rock_pos])
        if all(0 <= pos[0] <= 6 and pos not in formation for pos in next_pos):
            rock_pos = next_pos
        
        next_pos = set([add_t(pos, (0,-1)) for pos in rock_pos])
        while not any(pos in formation for pos in next_pos):
            rock_pos = next_pos

            move = (1,0) if instructions[i] == '>' else (-1,0)
            i = (i + 1) % len(instructions)
            next_pos = set([add_t(pos, move) for pos in rock_pos])
            if all(0 <= pos[0] <= 6 and pos not in formation for pos in next_pos):
                rock_pos = next_pos
            
            next_pos = set([add_t(pos, (0,-1)) for pos in rock_pos])
        
        for pos in rock_pos:
            heights[pos[0]] = max(heights[pos[0]], pos[1])
            formation.add(pos)
        r = (r + 1) % 5
        rock += 1
            
    return max(heights)

def add_t(tuple1, tuple2):
    return tuple([tuple1[i] + tuple2[i] for i in range(len(tuple1))])

data = open('day17input.txt').read().strip().splitlines()
print(part_one(data))