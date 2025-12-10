with open("./day_05/day_05.txt") as fin:
    lines = fin.read()

pairs, ids = [line.split('\n') for line in lines.split('\n\n')]

pairs = [(int(line.split("-")[0]), int(line.split("-")[1])) for line in pairs]
pairs = sorted(pairs)
pair_ptr = pairs[0]
count = 0

for pair in pairs[1:]:
    if pair[1] <= pair_ptr[1]:
        pass
    elif pair[0] > pair_ptr[1]:
        count += 1 + (pair_ptr[1] - pair_ptr[0])
        pair_ptr = pair
    elif pair[0] <= pair_ptr[1]:
        pair_ptr = (pair_ptr[0], pair[1])

count += 1 + (pair_ptr[1] - pair_ptr[0])

print(f"Part 2: {count}")