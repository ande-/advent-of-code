def day3part1():
  input = open("../../inputs/day3/input.txt")

  grid = []
  for x in input:
    grid.append(list(x.strip()))

  count = 0

  for i in range(0, len(grid)):
    for j in range(0, len(grid[i])):
      if grid[i][j] == '#':
        count += checkForSquare(grid, i, j)

  return count


def checkForSquare(grid, i, j):
  count = 0
  row = grid[i]
  for x in range(j+1, len(row)):
    if row[x] == '#': 
      distance = x-j
      y = i + distance
       # check other row and diagonal
      if (y < len(grid)) and grid[y][j] == "#" and grid[y][x] == "#":
        count += 1

  return count

      
print(day3part1())
