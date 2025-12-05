from helper import *

def part_one(inp):
    ans = 0
    for line in inp:
        _, card = line.split(': ')
        winning, have = card.split(' | ')
        num_winning = 0
        have = have.split()
        winning = winning.split()
        for num in have:
            if num in winning:
                num_winning += 1
        
        if num_winning > 0:
            ans += 2**(num_winning - 1)
    return ans


def part_two(inp):
    card_win_count = {x:1 for x in range(1, len(inp)+1)}
    ans = 0
    for card_num, line in enumerate(inp, start=1):
        card_num = int(card_num)
        _, card = line.split(': ')
        winning, have = card.split(' | ')
        num_winning = 0
        have = have.split()
        winning = winning.split()
        for num in have:
            if num in winning:
                num_winning += 1

        for i in range(1, num_winning+1):
            if card_num + i <= len(inp)+1:
                card_win_count[card_num+i] += card_win_count[card_num]
    
    for wins in card_win_count.values():
        ans += wins
        
    return ans

data = open('Day4input.txt').read().strip().split('\n')
print(part_one(data))
print(part_two(data))