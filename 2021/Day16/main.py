def partone(inp):
	hexi = inp[0]
	bina = ''.join(hex_to_bin(hexi))

	print(version_sum(bina)[0])


def version_sum(packet):
	print(packet)
	version = int(packet[:3], 2)
	print(version)
	t = int(packet[3:6], 2)
	print(t)

	if t == 4:
		ind = 6
		while True:
			if packet[ind] == '1':
				ind += 5
				continue
			else:
				break

		print(ind +5)
		return version, ind + 5

	else:
		i = packet[6]

		if i == '0':
			l = int(packet[7:22], 2)
			v_sum = version
			start_ind = 22
			while start_ind - 22 < l:
				v, ind = version_sum(packet[start_ind:l + 22])
				v_sum += v
				start_ind += ind

			print(start_ind)
			return (v_sum, start_ind)

		else:
			l = int(packet[7:18], 2)
			total_packets = 0
			v_sum = version
			start_ind = 18
			while total_packets < l:
				v, ind = version_sum(packet[start_ind:])
				total_packets += 1
				v_sum += v
				start_ind += ind

			print(start_ind)
			return v_sum, start_ind

packet_ind = 0
def value_of_packet(packet):
	t = int(packet[3:6], 2)
	values = []

	global packet_ind
	packet_ind += 1

	if t == 4:
		ind = 6
		value = ''
		while True:
			value += packet[ind + 1: ind + 5]
			if packet[ind] == '1':
				ind += 5
				continue
			else:
				break

		print('Packet: ', packet_ind, 'Value: ', value,)
		return int(value, 2), ind + 5

	else:
		i = packet[6]

		if i == '0':
			l = int(packet[7:22], 2)
			values = []
			start_ind = 22
			while start_ind - 22 < l:
				v, ind = value_of_packet(packet[start_ind:l + 22])
				values.append(v)
				start_ind += ind

		else:
			l = int(packet[7:18], 2)
			total_packets = 0
			values = []
			start_ind = 18
			while total_packets < l:
				v, ind = value_of_packet(packet[start_ind:])
				total_packets += 1
				values.append(v)
				start_ind += ind

		if t == 0:
			value = sum(values)
		elif t == 1:
			value = 1
			for val in values:
				value *= val
		elif t == 2:
			value = min(values)
		elif t == 3:
			value = max(values)
		elif t == 5:
			value = int(values[0] > values[1])
		elif t == 6:
			value = int(values[0] < values[1])
		elif t == 7:
			value = int(values[0] == values[1])

		print("Packet: ", packet_ind, "Value: ", value)
		return value, start_ind


def part_two(inp):
	hexi = inp[0]
	bina = ''.join(hex_to_bin(hexi))

	print(value_of_packet(bina)[0])


def hex_to_bin(h):
	hex_lookup = {"0": '0000',
	              '1': '0001',
	              '2': '0010',
	              '3': '0011',
	              '4': '0100',
	              '5': '0101',
	              '6': '0110',
	              '7': '0111',
	              '8': '1000',
	              '9': '1001',
	              'A': '1010',
	              'B': '1011',
	              'C': '1100',
	              'D': '1101',
	              'E': '1110',
	              'F': '1111'}
	res = []
	for char in h:
		res.append(hex_lookup[char])

	return res


if __name__ == "__main__":
	with open(r"input.txt") as f:
		lines = []
		for line in f.readlines():
			lines.append(line.strip())

	sample = ['620080001611562C8802118E34']

	#partone(lines)
	part_two(lines)
