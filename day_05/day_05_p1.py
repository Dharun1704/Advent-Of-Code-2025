with open("./day_05/day_05.txt") as fin:
    lines = fin.read()

pairs, ids = [line.split('\n') for line in lines.split('\n\n')]

pairs = [(int(line.split("-")[0]), int(line.split("-")[1])) for line in pairs]
ids = [int(line) for line in ids]
count = 0

for id in ids:
    for pair in pairs:
        if id >= pair[0] and id <= pair[1]:
            count += 1
            break

print(f'Part 1: {count}')

