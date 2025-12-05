from collections import defaultdict


with open('Day22\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(line.strip())

    
ans = 0
dickshonary = defaultdict(int)

for buyer in lines:
    seen = set()
    secret = int(buyer)
    seq = ()
    for i in range(2000):
        price = int(str(secret)[-1])
        if i != 0:
            change = price - last_price
            seq += (change,)
            if i > 4:
                seq = seq[1:]
            if i > 3 and seq not in seen:
                seen.add(seq)
                dickshonary[seq] += price

        secret ^= (secret*64)
        secret %= 16777216

        secret ^= (secret//32)
        secret %= 16777216

        secret ^= (secret*2048)
        secret %= 16777216

        last_price = price

max_val = 0
max_seq = ''
for key, val in dickshonary.items():
    if val > max_val:
        max_val = val
        max_seq = key

print(max_val)
    
