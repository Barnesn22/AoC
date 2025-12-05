from functools import lru_cache

def part_one(inp):
	differences = [0, 0, 0, 0]
	sorted_inp = sorted(inp)
	for ind in range(1, len(inp)):
		difference = sorted_inp[ind] - sorted_inp[ind-1]
		differences[difference] += 1

	return differences[1]*differences[3]

@lru_cache
def num_ways(start, end, adapters):
	if start == end:
		return 1

	else:
		ways = 0
		for adapter in adapters:
			if 0 < adapter - start <= 3:
				ways += num_ways(adapter, end, adapters)

		return ways


with open('Day10input.txt') as f:
	lines = [0]
	for line in f.readlines():
		lines.append(int(line.strip()))
	lines.append(3+max(lines))
	lines = sorted(lines)

print(num_ways(0, max(lines), tuple(lines)))