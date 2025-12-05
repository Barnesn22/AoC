def part_one(inp):
	already_run = set()
	acc = 0
	i = 0
	while i < len(inp):
		line = inp[i]
		if i in already_run:
			return acc, i
		already_run.add(i)
		if line.startswith('acc'):
			acc = eval(str(acc)+line.split(' ')[1])
			i+=1
		elif line.startswith('nop'):
			i+=1
		else:
			i = eval(str(i) + line.split(' ')[1])

	return acc, i


def part_two(inp):

	for ind, line in enumerate(inp):
		jump = False
		nope = False
		if line.startswith('jmp'):
			jump = True
			inp[ind] = line.replace('jmp', 'nop')
		if line.startswith('nop'):
			nope = True
			inp[ind] = inp[ind].replace('nop', 'jmp')

		acc, i = part_one(inp)
		if i == len(inp):
			return acc

		if jump:
			inp[ind] = line.replace('nop', 'jmp')
		else:
			inp[ind] = line.replace('jmp', 'nop')


with open('Day8input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

print(part_one(lines))
print(part_two(lines))