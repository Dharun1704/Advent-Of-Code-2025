with open("./day_03/day_03.txt") as fin:
    lines = fin.readlines()

def get_largest_k_digit_subsequence(line, k):
    line = line.strip()
    stack = []
    remaining = len(line) - k
    for c in line:
        while remaining > 0 and stack and stack[-1] < c:
            stack.pop()
            remaining += -1
        stack.append(c)

    return int(''.join(stack[:k])) # get only the first k digits from the stack

ans_part_1, ans_part_2 = 0, 0

for line in lines:
    #part 1 solution
    ans_part_1 += get_largest_k_digit_subsequence(line, 2)

    #part 2 solution
    ans_part_2 += get_largest_k_digit_subsequence(line, 12)

print(f"Part 1 : {ans_part_1} | Part 2 : {ans_part_2}")