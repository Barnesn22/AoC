def part_one(inp):
	sum = 0
	for line in inp:
		line = line.replace('(', '[')
		line = line.replace(')', ']')
		line = '[' + line + ']'
		line = line.replace(' ', ',').replace('*', '"*"').replace('+', '"+"')
		val = evaluate(eval(line))
		print(line, val)
		sum += val

	print(sum)

def evaluate(equation):
	if isinstance(equation, int):
		return equation
	else:
		if len(equation) >= 3:
			for ind, char in enumerate(equation):
				if char == "+":
					value = [eval(str(evaluate(equation[ind-1])) + char + str(evaluate(equation[ind+1])))]
					new_equation = equation[:ind-1] + value + equation[ind+2:]
					return evaluate(new_equation)

			for ind, char in enumerate(equation):
				if char == "*":
					value = [eval(str(evaluate(equation[ind-1])) + char + str(evaluate(equation[ind+1])))]
					new_equation = equation[:ind-1] + value + equation[ind + 2:]
					return evaluate(new_equation)

		else:
			return equation[0]




with open('Day18input.txt') as f:
	lines = []
	for line in f.readlines():
		lines.append(line.strip())

part_one(lines)
