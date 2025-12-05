

def part_one(file):
	rules = {}
	with open('Day19input.txt') as f:
		for line in f:
			line = line.strip()
			if line == '':
				break
			rule_num, rule = line.split(': ')
			rule_num = int(rule_num)
			if '|' in rule:
				rule1, rule2 = rule.split(' | ')
				rule1 = [int(val) for val in rule1.split(' ')]
				rule2 = [int(val) for val in rule2.split(' ')]
				for i in range(len(rule1)):
					rule1[i] = int(rule1[i])

				for i in range(len(rule2)):
					rule2[i] = int(rule2[i])

				rules[rule_num] = (rule1, rule2)

			else:
				if 'a' in line:
					rules[rule_num] = 'a'
				elif 'b' in line:
					rules[rule_num] = 'b'
				else:
					rules[rule_num] = tuple([[int(val) for val in rule.split(' ')]])
		messages = []
		for line in f:
			messages.append(line.strip())

	num_matches = 0
	for message in messages:
		follows, index = follows_rule(message, 0, 0, rules)
		if follows and len(message) == index:
			num_matches += 1

	print(num_matches)


def follows_rule(message, ind, rule, rules):
	if isinstance(rule, str):
		return message[ind] == rule, ind+1

	else:
		if isinstance(rule, list):
			valid = True
			index = ind
			for i, r in enumerate(rule):
				follows, index = follows_rule(message, index, r, rules)
				if not follows:
					valid = False
					break

			return valid, index

		if isinstance(rule, tuple):
			valid = False
			index = ind

			for i, r in enumerate(rule):
				follows, index = follows_rule(message, ind, r, rules)
				if follows:
					valid = True
					break
			return valid, index

		if isinstance(rule, int):
			return follows_rule(message, ind, rules[rule], rules)







part_one('Day19input.txt')





