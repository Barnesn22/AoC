from helper import *
from collections import Counter

def part_one(inp):
    ans = 0
    hands = [[] for _ in range(7)]
    for line in inp:
        hand, bid = line.split()
        bid = int(bid)
        card_counts = {}
        for card in hand:
            if card in card_counts:
                card_counts[card] += 1
            else:
                card_counts[card] = 1
        

        if len(card_counts) == 5:
            hands[0].append((hand, bid))
        elif len(card_counts) == 4:
            hands[1].append((hand, bid))
        elif len(card_counts) == 3:
            if max(card_counts.values()) == 2:
                hands[2].append((hand, bid))
            else:
                hands[3].append((hand, bid))
        elif len(card_counts) == 2:
            if max(card_counts.values()) == 3:
                hands[4].append((hand, bid))
            else:
                hands[5].append((hand, bid))
        else:
            hands[6].append((hand, bid))

    sorted_hands = []   
    for hand_type in hands:
        sorted_hands.append(sorted(hand_type, key=priority_getter))
    
    i = 1
    for hand_type in sorted_hands:
        for hand in hand_type[::-1]:
            ans += hand[1] * i
            i += 1

    return ans

def priority_getter(key):
    cards = ['A', 'K', 'Q',  'T', '9', '8', '7', '6', '5', '4', '3', '2', 'J']
    priority = []
    mult = 5
    if isinstance(key, tuple):
        for card in key[0]:
            priority.append(cards.index(card))
        return priority
    else:
        return cards.index(key)


def part_two(inp):
    ans = 0
    hands = [[] for _ in range(7)]
    for line in inp:
        hand, bid = line.split()
        bid = int(bid)
        card_counts = Counter(hand)
        most_common = card_counts.most_common(1)[0][0]
        print(most_common)
        if card_counts["J"] == 5:
            card_counts["A"] = 5
        else:
            card_counts[most_common] += card_counts["J"]
        del card_counts["J"]

        
        if len(card_counts) == 5:
            hands[0].append((hand, bid))
        elif len(card_counts) == 4:
            hands[1].append((hand, bid))
        elif len(card_counts) == 3:
            if max(card_counts.values()) == 2:
                hands[2].append((hand, bid))
            else:
                hands[3].append((hand, bid))
        elif len(card_counts) == 2:
            if max(card_counts.values()) == 3:
                hands[4].append((hand, bid))
            else:
                hands[5].append((hand, bid))
        else:
            hands[6].append((hand, bid))

    sorted_hands = []   
    for hand_type in hands:
        sorted_hands.append(sorted(hand_type, key=priority_getter))
    
    i = 1
    for hand_type in sorted_hands:
        for hand in hand_type[::-1]:
            ans += hand[1] * i
            i += 1

    return ans

data = open("Day7input.txt").read().strip().split("\n")
print(['A', 'K', 'Q', 'J', 'T', '9', '8', '7', '6', '5', '4', '3', '2'].index('3'))
print(part_one(data))
print(part_two(data))