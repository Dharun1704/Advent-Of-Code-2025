with open("./day_03/day_03.txt") as fin:
    lines = fin.readlines()

ans = 0
for line in lines:
    ones_digit = -1
    max_num = -1
    for c in reversed(line.strip()):
        digit = int(c)
        if ones_digit != -1:
            num = digit * 10 + ones_digit
            max_num = max(max_num, num)
        ones_digit = max(ones_digit, digit)
    print(max_num)
    ans += max_num

print(f"Total: {ans}")

# Part 2 contains one stop solution for both parts
# Create a method to return greatest k digit subsequence while maintaining the order.