def day3part1():
  input = open("../../inputs/day3/input.txt")

  grid = []
  for x in input:
    grid.append(list(x.strip()))

  count = 0
  squares = []

  for i in range(0, len(grid)):
    for j in range(0, len(grid[i])):
      if grid[i][j] == '#':
        first = (i, j)
        for i2 in range(i, len(grid)):
          for j2 in range(j, len(grid[i])):
            if grid[i2][j2] == '#' and not (i2 == i and j2 == j):
              second = (i2, j2)

              disti = i2 - i 
              distj = j2 - j
              # this is the key
              third = checkForSquare(grid, i2+distj, j2-disti)
              fourth = checkForSquare(grid, i+distj, j-disti)

              if third and fourth:
                square = {first, second, third, fourth}
                if square not in squares:
                  squares.append(square)
                  count += 1

  return count

def getSecondSpot(grid, starti, startj):
  for i in range(starti, len(grid)):
    for j in range(startj, len(grid[i])):
      if grid[i][j] == '#' and not (i == starti and j == startj):
        return (i, j)
        
def checkForSquare(grid, i, j):
  if i >= len(grid) or j >= len(grid[i]) or i < 0 or j < 0:
    return 
  elif grid[i][j] == "#":
    return (i, j)

print(day3part1())
