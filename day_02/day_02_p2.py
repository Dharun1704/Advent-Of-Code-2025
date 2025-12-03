import re

with open("./day_02/day_02.txt") as fin:
    line = fin.readline()

# regex
ans = 0
pattern_1 = r"(\d+)\1"   # two identical halves --> part 1
pattern_2 = r"(\d+)\1+"  # one or more repetitions of same substring  --> part 2
# (\d+)\1+
# 1st Capturing Group (\d+)
# \d matches a digit (equivalent to [0-9])
# + matches the previous token between one and unlimited times, as many times as possible, giving back as needed (greedy)
# \1 matches the same text as most recently matched by the 1st capturing group
# + matches the previous token between one and unlimited times, as many times as possible, giving back as needed (greedy)

for start, end in [[int(i) for i in ranges.strip().split('-')] for ranges in line.strip().split(',')]:
    for i in range(start, end + 1):
        if re.fullmatch(pattern_1, str(i)):
            ans += i
        elif re.fullmatch(pattern_2, str(i)):
            ans += i

print(ans)