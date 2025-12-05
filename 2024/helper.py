from math import lcm
from queue import LifoQueue

def get_neighbors(point, diag=True):
    neighbors = []
    if diag:
        for xx in range(point[0] - 1, point[0] + 2):
            for yy in range(point[1] - 1, point[1] + 2):
                if (xx,yy) != point:
                    neighbors.append((xx,yy))

    else:
        neighbors = [(point[0]+1, point[1]), 
                     (point[0]-1, point[1]),
                     (point[0], point[1]-1),
                     (point[0], point[1]+1)]
    return neighbors

def intersections(region1: tuple, region2: tuple):
    mins = [[region1[0][i], region2[0][i]] for i in range(len(region1[0]))]
    maxes = [[region1[1][i], region2[1][i]] for i in range(len(region1[1]))]
    
    intersect = True
    inters = []
    for i in range(len(region1)):
        max_of_mins = max(mins[i])
        min_of_max = min(maxes[i])

        if max_of_mins > min_of_max:
            intersect = True
            inters.append([max_of_mins, min_of_max])
        else:
            intersect = False
            inters.append([])
        
    if intersect:
        return inters
    else:
        return False
            

# Chinese Remainder Theorem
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

# mod_equations needs to be a list of (a,b) where x % b = a
def solve(mod_equations):
    equation = mod_equations[0]
    for e in mod_equations[1:]:
        equation = bez(equation, e)
    
    return ((equation[0] - 1) % equation[1]) + 1

def bfs(start, end, neighbors):
    q = LifoQueue()
    visited = set()
    parents = {}
    q.put(start)

    while q.qsize() > 0:
        v = q.get()
        
        if v == end:
            return parents
        for neighbor in neighbors[v]:
            if neighbor not in visited:
                q.put(neighbor)
                visited.add(neighbor)
                parents[neighbor] = v
    
    return False