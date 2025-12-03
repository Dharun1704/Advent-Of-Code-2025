import re

with open("./day_02/day_02.txt") as fin:
    line = fin.readline()

ranges = line.strip().split(',')
ans = 0
for r in ranges:
## brute force
    start, end = int(r.strip().split('-')[0]), int(r.strip().split('-')[1])
    for i in range(start, end + 1):
        id = str(i)
        if len(id) % 2 == 0:
            mid = int(len(id) / 2)
            if id[:mid] == id[mid:]:
                ans += i

print(ans)

# regex
ans = 0
pattern = r"(\d+)\1"
# (\d+)\1
# 1st Capturing Group (\d+)
# \d matches a digit (equivalent to [0-9])
# + matches the previous token between one and unlimited times, as many times as possible, giving back as needed (greedy)
# \1 matches the same text as most recently matched by the 1st capturing group

for start, end in [[int(i) for i in ranges.strip().split('-')] for ranges in line.strip().split(',')]:
    for i in range(start, end + 1):
        if re.fullmatch(pattern, str(i)):
            ans += i

print(ans)
