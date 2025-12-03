with open("./day_01/day_01.txt") as fin:
    lines = fin.readlines()

pointer = 50
password = 0

for line in lines:
    if line[0] == 'L': sign = -1
    elif line[0] == 'R': sign = 1
    steps = int(line[1:])

    pointer = (pointer + (sign * steps)) % 100
    if pointer == 0: password += 1

print(password)