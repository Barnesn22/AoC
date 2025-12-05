from line_profiler import LineProfiler

with open('Day22\input.txt') as f:
    lines = []
    for line in f.readlines():
        lines.append(int(line.strip()))

    
def fuck_you():
    ans = 0
    for buyer in lines:
        secret = int(buyer)
        for i in range(2000):
            secret = ((secret << 6) ^ secret) & 16777215

            secret = ((secret >> 5) ^ secret)

            secret = ((secret << 11) ^ secret) & 16777215

        ans += secret

    print(ans)

'''lp = LineProfiler()
wrapper = lp(fuck_you)
wrapper()
lp.print_stats()
'''
fuck_you()