def day6part1():
  input = open("../../inputs/day6/input.txt")

  lines = []
  for x in input:
    lines.append(str(x))

  graph = inputToGraph(lines)

  edges = set()
  for n in list(graph):
    if len(graph[n]) < 4:
      edges.add(n)

  return peelOnion(edges, set(), graph)


def peelOnion(layer, removed, graph):
  if len(removed) == len(graph) - 1:
    return layer.pop()
  nextLayer = set()
  for e in layer:
    removed.add(e)
  for e in layer:
    children = graph[e]
    for c in children:
      if not c in removed:
        nextLayer.add(c)
  return peelOnion(nextLayer, removed, graph)


# Make it easy to work with by having an entry for each node and all its neighbors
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

  # printing
  # for k in list(graph):
  #   print("%s: %s" % (k, graph[k]))

  return graph

print(day6part1())