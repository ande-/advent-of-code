import math 

def day6part2(given, find):
  input = open("../../inputs/day6/input.txt")

  lines = []
  for x in input:
    lines.append(str(x))

  graph = inputToGraph(lines)

  # coordinate grid: key is node, value is (x, y)
  # Build the grid from each corner starting at 0,0. Also I think I have to flip on the diagonal.
  # Then test whether the distance between the sample inputs is consistent with my grid.
  # If so, it's the correct orientation
  c = corners(graph)
  for corner in c:
    for neighbor in graph[corner]:
      #print("Corner: %s, %s is up" % (corner, neighbor))
      grid = buildGrid(graph, corner, neighbor)
      #printGrid(grid)
      found = testOrientation(given, grid, find)
      if found:
        return found

  return None 


def testOrientation(given, grid, find):
  a = list(given)[0]
  axi, ayi = grid[a]
  axf, ayf = given[a]
  adx = axf - axi
  ady = ayf - ayi

  b = list(given)[1]
  bxi, byi = grid[b]
  bxf, byf = given[b]
  bdx = bxf - bxi
  bdy = byf - byi

  if not adx == bdx or not ady == bdy:
    return False

  c = list(given)[2]
  cxi, cyi = grid[c]
  cxf, cyf = given[c]
  cdx = cxf - cxi
  cdy = cyf - cyi

  if not cdx == adx and ady == cdy:
    return False

  fxi, fyi = grid[find]
  fxf = fxi + cdx
  fyf = fyi + cdy

  return (fxf, fyf)


def buildGrid(graph, corner, firstUp):
  sideLength = math.ceil(math.sqrt(len(graph)))
  grid = {}

  grid[corner] = (0, 0)
  nodes = list(graph[corner])
  if (firstUp == nodes[0]):
    grid[nodes[0]] = (0, 1)
    grid[nodes[1]] = (1, 0)
  else: 
    grid[nodes[1]] = (0, 1)
    grid[nodes[0]] = (1, 0)

  while len(nodes) > 0:
    node = nodes.pop(0)
    x, y = grid[node]
    neighbors = []
    for n in graph[node]: 
      if not n in grid:
        neighbors.append(n)
    if not neighbors:
      if len(nodes) == 1:
        n = nodes[0]
        grid[n] = (sideLength-1, sideLength-1)
    elif len(neighbors) == 1:
        a = neighbors[0]
        up = None
        right = None
        # see if it's blocked from placing in a certain direction by another node
        for o in grid:
          i, j = grid[o]
          if i == x+1 and j == y:
            up = a
          elif i == x and j == y+1:
            right = a
            
        if up:
          grid[up] = (x, y+1)
        elif right:
          grid[right] = (x+1, y)
        else: 
          # see if it's blocked by an edge
          if x+1 >= sideLength-1:
            grid[a] = (x, y+1)
          elif y+1 >= sideLength-1:
            grid[a] = (x+1, y)
          else:
            print("ERROR: didn't place single")
    elif len(neighbors) == 2: 
      up = None
      right = None
      a = neighbors[0] 
      b = neighbors[1] 
      # to know where to place them, check if these neighbors have neighbors already in the grid
      for e in grid:
        i, j = grid[e]
        if e in graph[a]: 
          if x-1 == i and y+1 == j:
            up = a
          if x+1 == i and y-1 == j:
            right = a

        if e in graph[b]:
          if x-1 == i and y+1 == j:
            up = b
          if x+1 == i and y-1 == j:
            right = b

      if not up:
        up = a if right == b else b
      if not right:
        right = a if up == b else b

      grid[up] = (x, y+1)
      grid[right] = (x+1, y)
    elif len(neighbors) > 2:
      print("ERROR: too many neighbors")
      return
        
    nodes += neighbors

  return grid


def corners(graph):
  c = []
  for n in list(graph):
    if len(graph[n]) == 2:
      c.append(n)
  return c


def inputToGraph(input):
  nodes = set()
  for x in input:
    parts = x.strip().split("-")
    nodes.add(parts[0])
    connections = parts[1].split(",")
    for c in connections:
      nodes.add(c)

  graph = {}
  for n in nodes:
    graph[n] = []

  for x in input:
    parts = x.strip().split("-")
    key = parts[0]
    values = parts[1].split(",")
    newValues = list(set(graph[key]) | set(values))
    graph[key] = newValues
    for v in values:
      x = set(graph[v])
      x.add(key)
      graph[v] = x

  return graph


# def printGrid(coords):
#   size = math.ceil(math.sqrt(len(coords))), 
#   grid = []
#   for i in range(0, size):
#     row = []
#     for j in range(0, size):
#       row.append('')
#     grid.append(row)

#   for c in list(coords):
#     i, j = coords[c]
#     grid[i][j] = c

#   print(coords)
#   for row in grid:
#     print(row)


# sampleGiven = {
#   '1': (11, 20),
#   '2': (10, 22),
#   '3': (12, 20)
# }
# samplefind = '7'

given = {
  '1': (47,30),
  '2': (29,59),
  '3': (56,35),
}
find = '2026'

print(day6part2(given, find))