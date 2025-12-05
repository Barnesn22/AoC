from collections import defaultdict
data = open('Day2input.txt').read().strip().splitlines()

ans = 0
for line in data:
    count = 0
    r, letter, pword = line.split(' ')
    small, big = [int(i) for i in r.split('-')]
    letter = letter.replace(':', '')

    for char in pword:
        if char == letter:
            count += 1
    
    if small <= count <= big:
        ans += 1

print(ans)
            
ans = 0
for line in data:
    valid = True
    r, letter, pword = line.split(' ')
    first, second = [int(i) -1 for i in r.split('-')]
    letter = letter.replace(':', '')

    if pword[first] == pword[second] or letter not in pword[first] + pword[second]:
        valid = False
    
    if valid:
        ans += 1

print(ans)   

