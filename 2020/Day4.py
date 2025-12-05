
data = open('Day4input.txt').read().strip().split('\n\n')

ans = 0
for pp in data:
    pp = pp.replace('\n', ' ')
    fields = pp.split(' ')
    num_fields = 0
    for field in fields:
        if field.startswith('cid'):
            continue
        f, num = field.split(':')
        if f == 'byr' and 1920 <= int(num) <= 2002 and len(num) == 4:
            num_fields += 1
        elif f == 'iyr' and 2010 <= int(num) <= 2020 and len(num) == 4:
            num_fields += 1
        elif f == 'eyr' and 2020 <= int(num) <= 2030 and len(num) == 4:
            num_fields += 1
        elif f == 'hgt':
            if num.endswith('cm') and 150 <= int(num[:-2]) <= 193:
                num_fields += 1
            elif num.endswith('in') and  59 <= int(num[:2]) <= 76:
                num_fields += 1
        elif f == 'hcl' and num.startswith('#'):
            for char in num[1:]:
                if not char.isdigit() and char not in 'abcdef':
                    break
            else:
                num_fields += 1
        elif f == 'ecl' and num in ['amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth']:
            num_fields += 1
        elif f == 'pid' and len(num) == 9:
            num_fields += 1

        if num_fields == 7:
            ans += 1

print(ans)