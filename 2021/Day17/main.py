
def part_one(ranges, tickets):
	error_rate = 0
	for ticket in tickets:
		for value in ticket:
			invalid = True
			for range_pair in ranges:
				if (range_pair[0][0] <= value <= range_pair[0][1]) or (range_pair[1][0] <= value <= range_pair[1][1]):
					invalid = False
			if invalid:
				error_rate += value
				break

	return error_rate

tickets = []
with open('input.txt') as f:
	ranges = []
	for line in f:
		if line.strip() == "":
			break


		a, poop = line.strip().split(':')
		x, range_1, y, range_2 = poop.split(' ')
		range_1 = [int(val) for val in range_1.split('-')]
		range_2 = [int(val) for val in range_2.split('-')]
		ranges.append((range_1, range_2))

	for line in f:
		if line.strip() == "":
			break

	for line in f:
		if line.strip() == "":
			break

		if line.strip() == "nearby tickets:":
			continue

		ticket = [int(val) for val in line.strip().split(',')]
		tickets.append(ticket)



print(part_one(ranges, tickets))




