with open("./day_01/day_01.txt") as fin:
    lines = fin.readlines()

pointer = 50
count = 0

for line in lines:
    sign = -1 if line[0] == 'L' else 1
    steps = int(line[1:])
    for _ in range(steps):
        pointer = (pointer + sign) % 100
        if pointer == 0:
            count += 1

print(count)