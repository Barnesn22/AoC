data = open('Day6input.txt').read().strip().split('\n\n')

ans = 0
for group in data:
    questions = set()
    people = group.split('\n')
    for char in people[0]:
        if all(char in person for person in people):
            questions.add(char)
    ans += len(questions)
print(ans)