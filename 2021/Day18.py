def part_one(inp):
	for line in inp:
		snail_num = eval(line)
		print(reduce(snail_num, 0))

def reduce(num, depth):
	if isinstance(num, int):
		return num
	if depth == 4:
		print(num)
	else:
		reduce(num[0], depth+1)
		reduce(num[1], depth+1)

with open('Day18input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

part_one(lines)