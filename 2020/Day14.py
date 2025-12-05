def part_one(inp):
	mask = ''
	memory = {}
	sum = 0
	for line in lines:
		if line.startswith('mask'):
			mask = line.split(' = ')[1]

		else:
			address = line.split('[')[1].split(']')[0]
			value = bin(int(line.split(' = ')[1]))[2:]
			padding = ''.join(['0' for _ in range(len(mask)-len(value))])
			masked_val = apply_mask(padding+value, mask)

			memory[address] = int(masked_val, 2)

	for value in memory.values():
		sum += value
	return sum

def part_two(inp):
	mask = ''
	memory = {}
	sum = 0

	for line in lines:
		if line.startswith('mask'):
			mask = line.split(' = ')[1]

		else:
			address = bin(int(line.split('[')[1].split(']')[0]))[2:]
			value = int(line.split(' = ')[1])
			padding = ''.join(['0' for _ in range(len(mask)-len(address))])
			masked_addrs = apply_memory_mask(padding+address, mask)

			for addr in [int(''.join(i), 2) for i in masked_addrs]:
				memory[addr] = value

	for val in memory.values():
		sum += val

	return sum



def apply_memory_mask(address, mask):
	addrs = []
	address = list(address)

	for digit in range(len(address)):
		if mask[digit] == '0':
			continue

		if mask[digit] == '1':
			address[digit] = '1'
	addrs.append(address)
	for digit in range(len(address)):
		if mask[digit] == 'X':
			for i in range(len(addrs)):
				new_branch = addrs[i].copy()
				new_branch[digit] = '0'
				addrs[i][digit] = '1'
				addrs.append(new_branch)


	return addrs


def apply_mask(value, mask):
	reversed_value = value[::-1]
	reversed_mask = mask[::-1]
	new_val = ''
	for digit in range(len(reversed_value)):
		if reversed_mask[digit] == '1':
			new_val += '1'
		elif reversed_mask[digit] == '0':
			new_val += '0'

		else:
			new_val += reversed_value[digit]

	return new_val[::-1]

with open('Day14input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

print(part_two(lines))