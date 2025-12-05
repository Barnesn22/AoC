def part_one(inp):
	earliest_time = int(inp[0])
	buses = inp[1].split(',')

	best_bus = 0
	shortest_wait = 10000000000
	for bus in buses:
		if bus != 'x':
			bus = int(bus)
			wait_time = bus - earliest_time % bus
			if wait_time < shortest_wait:
				shortest_wait = wait_time
				best_bus = bus

	return shortest_wait * best_bus

def part_two(inp):
	buses = inp[1].split(',')
	i = 0
	first = int(buses[0])
	mult = first
	offset = 1
	while i < len(buses)-1:
		if buses[i+1] == 'x':
			offset += 1
			i+=1
			continue

		second = int(buses[i+1])
		x = 0
		while (first + mult*x + offset) % second != 0:
			x+=1

		new_first = first + mult*x
		new_mult = lcm(second, mult)
		mult = new_mult
		first = new_first
		offset += 1
		i += 1
	print(first)

def gcd(a, b):
	if a == b:
		return a
	else:
		sub = max(a,b) // min(a,b) - 1
		if sub == 0:
			sub = 1
		second = max(a,b) - sub*min(a,b)
		return gcd(min(a,b), second)

def lcm(a, b):
	return a * b // gcd(a, b)

def test():
	for i in range(6901, 995151):
		if i % 67 == 0 and (i + 1) % 7 == 0 and (i + 2) % 59 == 0:
			print(i)

with open('Day13input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

#print(part_one(lines))
part_two(lines)
#test()