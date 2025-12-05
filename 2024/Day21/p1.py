from itertools import permutations

with open('Day21\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

key_coords = {'0': (3, 1),
              '1': (2, 0),
              '2': (2, 1),
              '3': (2, 2),
              '4': (1, 0),
              '5': (1, 1),
              '6': (1, 2),
              '7': (0, 0),
              '8': (0, 1),
              '9': (0, 2),
              'A': (3, 2)}

arrow_coords = {'^': (0, 1),
                '<': (1, 0),
                'v': (1, 1),
                '>': (1, 2),
                'A': (0, 2)}

def get_arrow_path(path, mapping, empty):
    start_key = 'A'
    arrow_path = ''
    for i in range(len(path)):
        next_key = path[i]
        dr = mapping[next_key][0] - mapping[start_key][0]
        dc = mapping[next_key][1] - mapping[start_key][1]
        
        rdir = "^" if dr < 0 else "v"
        cdir = "<" if dc < 0 else ">"

        if mapping[start_key][0] + dr == empty[0] and mapping[start_key][1] == empty[1]:
            arrow_path += cdir*abs(dc) + rdir*abs(dr) + 'A'
        elif mapping[start_key][0] == empty[0] and mapping[start_key][1] + dc == empty[1]:
            arrow_path += rdir*abs(dr) + cdir*abs(dc) + 'A'
        else:
            arrow_path += cdir*abs(dc) + rdir*abs(dr) + 'A'
        start_key = next_key
    
    return arrow_path

ans = 0
for code in lines:
    total = 0
    start_key = 'A'
    for i in range(len(code)):
        next_key = code[i]
        dr = key_coords[next_key][0] - key_coords[start_key][0]
        dc = key_coords[next_key][1] - key_coords[start_key][1]
        
        rdir = "^" if dr < 0 else "v"
        cdir = "<" if dc < 0 else ">"

        paths = []
        if key_coords[start_key][0] + dr == 3 and key_coords[start_key][1] == 0:
            paths = [cdir*abs(dc) + rdir*abs(dr) + 'A']
        elif key_coords[start_key][0] == 3 and key_coords[start_key][1] + dc == 0:
            paths = [rdir*abs(dr) + cdir*abs(dc) + 'A']
        else:
            paths = [cdir*abs(dc) + rdir*abs(dr) + 'A']

        min_length = float('inf')
        for path in paths:
            arrow_path = get_arrow_path(path, arrow_coords, (0,0))
            my_path = get_arrow_path(arrow_path, arrow_coords, (0,0))
            if len(my_path) < min_length:
                min_length = len(my_path)
                min_path = my_path
                min_arrow = arrow_path
                min_p = path
        
        #print(path, arrow_path, my_path)
        total += min_length
        start_key = next_key
            

    print(f'{code}: {total}')
    ans += total*int(code[:-1])

print(ans)