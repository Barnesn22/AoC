import re

with open('Day17\input.txt') as f:
    registers = {}

    for line in f.readlines():
        if line == '\n':
            continue

        if 'Register' in line:
            registers[line[9]] = int(re.findall('\d+', line)[0])
        
        else:
            program = [int(i) for i in  line.split(' ')[1].strip().split(',')]
