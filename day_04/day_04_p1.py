with open("./day_04/day_04.txt") as fin:
    grid = fin.readlines()


def remove_roll(n, m, grid, grid_new, dirs):
    ans = 0
    for i in range(0, n):
        for j in range(0, m):
            if grid[i][j] == '@':
                count = 0
                # print(f"i, j -- {i, j}")
                for dir in dirs:
                    x = i + dir[0]
                    y = j + dir[1]
                    if x >= 0 and y >= 0 and x <= n - 1 and y <= m - 1 and grid[x][y] == '@' :
                        count += 1
                if count < 4:
                    # print(f"condition satisfied for (i, j) : {i, j}")
                    # print("--------------")
                    ans += 1
                    grid_new[i][j] = '.'
                else:
                    grid_new[i][j] = grid[i][j]
            else:
                grid_new[i][j] = grid[i][j]
    return grid_new, ans

grid = [row.strip() for row in grid]

dirs = [[0, 1], [0, -1], [1, 1], [1, -1], [1, 0], [-1, 0], [-1, 1], [-1, -1]]

n, m = len(grid), len(grid[0])
print(n, m)

grid_new = [['.' for _ in range(m)] for _ in range(n)]

total_grid = 0

grid_new, result = remove_roll(n, m, grid, grid_new, dirs)

print(f'Part 1: {result}')

# Part 2 - loop till the returned ans is zero
while(result != 0):
    total_grid += result
    grid_new, result = remove_roll(n, m, grid_new, [['.' for _ in range(m)] for _ in range(n)], dirs)


print(f"Part 2: {total_grid}")