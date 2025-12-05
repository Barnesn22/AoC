def part_one(inp):
	algorithm = inp[0]
	lit_pixels = set()
	for y, line in enumerate(inp[2:]):
		for x, char in enumerate(line):
			if char == "#":
				lit_pixels.add((x,y))

	output(lit_pixels)
	for _ in range(2):
		min_x = min([pixel[0] for pixel in lit_pixels])
		max_x = max([pixel[0] for pixel in lit_pixels])
		min_y = min([pixel[1] for pixel in lit_pixels])
		max_y = max([pixel[1] for pixel in lit_pixels])

		new_lit_pixels = set()
		for x in range(min_x-1, max_x + 2):
			for y in range(min_y-1, max_y + 2):
				pixel_string = ''
				for neighbor in get_neighbors((x,y)):
					if neighbor in lit_pixels:
						pixel_string += '#'
					else:
						pixel_string += '.'

				bit_string = pixel_string.replace('.', '0').replace('#', '1')
				alg_index = int(bit_string, 2)
				if algorithm[alg_index] == '#':
					new_lit_pixels.add((x,y))

		lit_pixels = new_lit_pixels

	output(lit_pixels)
	print(len(lit_pixels))

def output(lit_pixels):
	min_x = min([pixel[0] for pixel in lit_pixels])
	max_x = max([pixel[0] for pixel in lit_pixels])
	min_y = min([pixel[1] for pixel in lit_pixels])
	max_y = max([pixel[1] for pixel in lit_pixels])

	output = [['.' for x in range(min_x-1, max_x + 2)] for y in range(min_y-1, max_y + 2)]
	for pixel in lit_pixels:
		x = pixel[0] - min_x + 1
		y = pixel[1] - min_y + 1
		output[y][x] = "#"

	for row in output:
		print(''.join(row))
	print()

def get_neighbors(point):
	neighbors = []
	for y in range(point[1]-1, point[1]+2):
		for x in range(point[0]-1, point[0]+2):
			neighbors.append((x,y))
	return neighbors

with open('Day20input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line)

part_one(lines)