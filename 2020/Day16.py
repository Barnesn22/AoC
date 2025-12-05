data = open('Day16input.txt').read().strip()
r, yours, nearby = data.split('\n\n')
r = r.split('\n')
yours = yours.split('\n')
nearby = nearby.split('\n')

ranges = {}
for line in r:
    name, rest = line.split(': ')
    first, second = rest.split(' or ')
    first = tuple([int(i) for i in first.split('-')])
    second = tuple([int(i) for i in second.split('-')])
    ranges[name] = (first, second)

ans = 0
valid_tickets = []
for ticket in nearby[1:]:
    ticket_valid = True
    for val in ticket.split(','):
        valid = False
        for rs in ranges.values():
            for r in rs:
                if r[0] <= int(val) <= r[1]:
                    valid = True
                    break
            if valid:
                break
        if not valid:
            ticket_valid = False
            ans += int(val)
            break
    if ticket_valid:
        valid_tickets.append(ticket.split(','))
print(ans)

positions = {}
for col in range(len(valid_tickets[0])):
    vals = [int(ticket[col]) for ticket in valid_tickets]

    for f in ranges.keys():
        first, second = ranges[f]
        if all(first[0] <= val <= first[1] or second[0] <= val <= second[1] for val in vals):
            positions[f] = col

ans = 1
for field in ranges.keys():
    if field.startswith('departure'):
        print(int(yours[1].split(',')[positions[field]]))
        ans *= int(yours[1].split(',')[positions[field]])

print(ans)

        