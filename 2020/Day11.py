def part_one(inp):
	floor = {}
	for y, line in enumerate(inp):
		for x, char in enumerate(line):
			floor[(x,y)] = char

	run = True
	while run:
		'''output = [['.' for x in range(len(inp[0]))] for y in range(len(inp))]
		for chair in floor:
			output[chair[1]][chair[0]] = floor[chair]
		for row in output:
			print(''.join(row))
		print()'''


		run = False
		new_floor = floor.copy()

		for chair in floor:
			neighbors = get_neighbors(chair, floor, inp)
			num_occupied = 0
			for neighbor in neighbors:
				if neighbor in floor:
					if floor[neighbor] == '#':
						num_occupied += 1

			if floor[chair] == 'L':
				if num_occupied == 0:
					run = True
					new_floor[chair] = '#'
			elif floor[chair] == '#':
				if num_occupied >= 5:
					run = True
					new_floor[chair] = 'L'

		floor = new_floor
	occupied = 0
	for chair in floor:
		if floor[chair] == '#':
			occupied += 1
	return occupied



def get_neighbors(point, floor, inp):
	neighbors = []
	x = point[0]
	y = point[1]
	adj_x = x - 1
	while (adj_x, y) in floor and floor[(adj_x, y)] not in ['#', 'L']:
		adj_x -= 1
	left = (adj_x, y)
	neighbors.append(left)

	adj_x = x + 1
	while (adj_x, y) in floor and floor[(adj_x, y)] not in ['#', 'L']:
		adj_x += 1
	right = (adj_x, y)
	neighbors.append(right)

	adj_x = x + 1
	adj_y = y + 1
	while (adj_x, adj_y) in floor and floor[(adj_x, adj_y)] not in ['#', 'L']:
		adj_x += 1
		adj_y += 1
	bot_right = (adj_x, adj_y)
	neighbors.append(bot_right)

	adj_x = x + 1
	adj_y = y - 1
	while (adj_x, adj_y) in floor and floor[(adj_x, adj_y)] not in ['#', 'L']:
		adj_x += 1
		adj_y -= 1
	top_right = (adj_x, adj_y)
	neighbors.append(top_right)

	adj_x = x - 1
	adj_y = y + 1
	while (adj_x, adj_y) in floor and floor[(adj_x, adj_y)] not in ['#', 'L']:
		adj_x -= 1
		adj_y += 1
	bot_left = (adj_x, adj_y)
	neighbors.append(bot_left)

	adj_x = x - 1
	adj_y = y - 1
	while (adj_x, adj_y) in floor and floor[(adj_x, adj_y)] not in ['#', 'L']:
		adj_x -= 1
		adj_y -= 1
	top_left = (adj_x, adj_y)
	neighbors.append(top_left)

	adj_y = y + 1
	while (x, adj_y) in floor and floor[(x, adj_y)] not in ['#', 'L']:
		adj_y += 1
	down = (x, adj_y)
	neighbors.append(down)

	adj_y = y - 1
	while (x, adj_y) in floor and floor[(x, adj_y)] not in ['#', 'L']:
		adj_y -= 1
	up = (x, adj_y)
	neighbors.append(up)

	return neighbors


with open('Day11input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

print(part_one(lines))