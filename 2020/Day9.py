def part_one(inp):
	for ind, num in enumerate(inp[25:]):
		num = int(num)
		preamble = [int(val) for val in inp[ind:ind+25]]
		valid = False
		for val in preamble:
			for other_val in preamble:
				if num == val + other_val:
					valid = True

		if not valid:
			return num

def part_two(inp):
	for ind in range(len(inp)):
		i = ind
		elements = []
		contiguous_sum = 0
		while contiguous_sum < 167829540:
			num = int(inp[i])
			elements.append(num)
			contiguous_sum+=num
			i+=1

		if contiguous_sum == 167829540:
			print(elements)
			return max(elements) + min(elements)



with open('Day9input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

print(part_two(lines))