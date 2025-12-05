data = open('Day1input.txt').read().strip().splitlines()

for line in data:
    for other_line in data:
        for next_line in data:
            if int(line) + int(other_line) + int(next_line) == 2020:
                print(int(line)*int(other_line)*int(next_line))