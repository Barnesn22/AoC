def add_dir(pos, dir):
    r, rx, ry = pos
    dx, dy = dir

    return (r, rx+dx, ry+dy)

def move_regions(pos, dir, transitions):
    new_r, new_d = transitions[(pos[0], dir)]
    rotation = (dir - new_d) % 4
    new_pos = (pos[1] % 50, pos[2] % 50)

    for _ in range(rotation):
        new_pos = (new_pos[1], 49 - new_pos[0])
    
    return new_r, new_pos[0], new_pos[1], new_d

    
def net_pos(pos):
    r, x, y = pos
    #   0 1
    #   2
    # 4 3
    # 5
    faces = [         (50, 0),(100, 0),
                      (50, 50),
             (50, 100),(0, 100),
             (0, 150)]
    net_x = faces[r][0] + x
    net_y = faces[r][1] + y

    return net_x, net_y


def part_two(inp):
    instructions = inp[-1]
    i = 0
    D = [(1,0), (0,1), (-1,0), (0,-1)]
    d = 0

    #   0 1
    #   2
    # 4 3
    # 5
    faces = [         (50, 0),(100, 0),
                      (50, 50),
             (50, 100),(0, 100),
             (0, 150)]

    # d = 0: R, 1: D, 2: L, 3: U
    # r, d
    transitions = {
        (0,0): (1,0), (0,1): (2,1), (0,2): (4,0), (0,3): (5,0),
        (1,0): (3,2), (1,1): (2,2), (1,2): (0,2), (1,3): (5, 3),
        (2,0): (1,3), (2,1): (3,1), (2,2): (4,1), (2,3): (0,3),
        (3,0): (1,2), (3,1): (5,2), (3,2): (4,2), (3,3): (2,3),
        (4,0): (3,0), (4,1): (5,1), (4,2): (0,0), (4,3): (2,0),
        (5,0): (3,3), (5,1): (1,1), (5,2): (0,1), (5,3): (4,3)
    }

    # r, rx, ry
    pos = (0, 0, 0)
    while i < len(instructions):
        mag = ''
        while i < len(instructions) and instructions[i] not in 'RL':
            mag += instructions[i]
            i += 1
        mag = int(mag)

        for _ in range(mag):
            nr, nx, ny = add_dir(pos, D[d])
            new_d = d
            if not (0 <= nx < 50 and 0 <= ny < 50):
                nr, nx, ny, new_d = move_regions((nr,nx,ny), d, transitions)
            
            x, y = net_pos((nr, nx, ny))
            if inp[y][x] == '#':
                break

            pos = (nr, nx, ny)
            d = new_d

        if i < len(instructions):
            if instructions[i] == 'R':
                d = (d + 1) % 4
            elif instructions[i] == 'L':
                d = (d - 1) % 4

        i += 1
    x,y = net_pos(pos)
    return 1000*(y+1) + 4*(x+1) + d

data = open('Day22input.txt').read().splitlines()
print(part_two(data))
transitions = {
        (0,0): (1,0), (0,1): (2,1), (0,2): (4,1), (0,3): (5,0),
        (1,0): (3,2), (1,1): (2,2), (1,2): (0,2), (1,3): (5, 3),
        (2,0): (1,3), (2,1): (3,1), (2,2): (4,1), (2,3): (0,3),
        (3,0): (1,2), (3,1): (5,2), (3,2): (4,2), (3,3): (2,3),
        (4,0): (3,0), (4,1): (5,1), (4,2): (0,0), (4,3): (2,0),
        (5,0): (3,3), (5,1): (1,1), (5,2): (0,1), (5,3): (4,3)
    }
#print(move_regions((0,-1,0), 2, transitions))
