def part_one(inp):
	bearings = ['east', 'south', 'west', 'north']
	bearing_ind = 0
	facing = bearings[bearing_ind]
	point = [0,0]
	for line in inp:
		if line.startswith('N'):
			point = move(point, 'north', int(line[1:]))
		if line.startswith('S'):
			point = move(point, 'south', int(line[1:]))
		if line.startswith('E'):
			point = move(point, 'east', int(line[1:]))
		if line.startswith('W'):
			point = move(point, 'west', int(line[1:]))

		if line.startswith('L'):
			bearing_ind -= int(line[1:]) // 90
			bearing_ind %= 4
			facing = bearings[bearing_ind]
		if line.startswith('R'):
			bearing_ind += int(line[1:]) // 90
			bearing_ind %= 4
			facing = bearings[bearing_ind]

		if line.startswith('F'):
			point = move(point, facing, int(line[1:]))

	return abs(point[0]) + abs(point[1])

def part_two(inp):
	direction_lookup = {'east': (1, 0),
	                    'west': (-1, 0),
	                    'north': (0, 1),
	                    'south': (0, -1)}
	bearings = ['east', 'south', 'west', 'north']
	bearing_ind = 0
	facing = bearings[bearing_ind]
	way_point = [10, 1]
	point = [0, 0]
	for line in inp:
		print([point[1], point[0]], [way_point[1], way_point[0]], line)
		if line.startswith('N'):
			way_point = move(way_point, direction_lookup['north'], int(line[1:]))
		if line.startswith('S'):
			way_point = move(way_point, direction_lookup['south'], int(line[1:]))
		if line.startswith('E'):
			way_point = move(way_point, direction_lookup['east'], int(line[1:]))
		if line.startswith('W'):
			way_point = move(way_point, direction_lookup['west'], int(line[1:]))

		if line.startswith('L'):
			for _ in range((int(line[1:]) // 90) % 4):
				way_point = [-way_point[1], way_point[0]]

		if line.startswith('R'):
			for _ in range((int(line[1:]) // 90) % 4):
				way_point = [way_point[1], -way_point[0]]


		if line.startswith('F'):
			point = move(point, way_point, int(line[1:]))

	return abs(point[0]) + abs(point[1])

def move(point, direction, amount):
	new_point = point
	new_point[0] += amount * direction[0]
	new_point[1] += amount * direction[1]

	return new_point


with open('Day12input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

print(part_two(lines))