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

output = []
i = 0
print(bin(registers['A']))
while i < len(program):
    operator = program[i]
    operand_num = program[i+1]

    if 0 <= operand_num <= 3:
        operand = operand_num
    elif operand_num == 4:
        operand = registers['A']
    elif operand_num == 5:
        operand = registers['B']
    elif operand_num == 6:
        operand = registers['C']
    
    if operator == 0:
        registers['A'] = registers['A'] // (2**operand)
    elif operator == 1:
        registers['B'] = registers['B'] ^ operand_num
    elif operator == 2:
        registers['B'] = operand % 8
    elif operator == 3 and registers['A'] != 0:
        i = operand_num - 2
    elif operator == 4:
        registers['B'] = registers['B'] ^ registers['C']
    elif operator == 5:
        output.append(str(operand % 8))
        print(operand % 8)
        print(bin(registers['A']), registers['A'])
    elif operator == 6:
        registers['B'] = registers['A'] // (2**operand)
    elif operator == 7:
        registers['C'] = registers['A'] // (2**operand)
    
    i += 2
    
print(','.join(output))
        