import numpy as np

def part_one(file):
	Rx = np.matrix([[1,0,0],
	                [0,0,-1],
	                [0,1,0]])

	Ry = np.matrix([[0,0,1],
	                [0,1,0],
	                [-1,0,0]])

	Rz = np.matrix([[0,-1, 0],
	                [1,0,0],
	                [0,0,1]])

	scanners = {}
	with open(file) as f:

		for line in f:
			line = line.strip()

			if line == '':
				continue

			if line.startswith('---'):
				scanner_num = int(line.split(' ')[2])
				scanners[scanner_num] = set()

			else:
				scanners[scanner_num].add(tuple([int(val) for val in line.split(',')]))
	correctly_oriented = {0: scanners[0]}

	for scanner in scanners:
		oriented = False

		for beacons in correctly_oriented.values():

			if len(beacons.union(scanners[scanner])) == 12:
				oriented = True
				break

		for _ in range(4):

			new_scanner_set = set()

			for beacon_pos in scanners[scanner]:
				new_scanner_set.add(np.asarray(beacon_pos).dot(Rx))

			for beacons in correctly_oriented.values():

				if len(beacons.union(scanners[scanner])) == 12:
					oriented = True
					break

			if oriented:
				break

		if oriented:
			break







part_one('Day19input.txt')



