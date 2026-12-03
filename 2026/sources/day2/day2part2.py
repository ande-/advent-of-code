from functools import cmp_to_key
from day2part1 import findDist, colorInts

def compare(a, b):
  if a == 'r':
      return -1
  elif b == 'r':
    return 1
  elif colorInts[a] > colorInts[b]:
      return -1
  elif colorInts[b] < colorInts[a]:
      return 1
  else:
      return 0

def day2part2():
  input = open("../../inputs/day2/input.txt").read()
  inputList = ["r"] + list(input)
  inputList = sorted(inputList,  key=cmp_to_key(compare))
  return findDist(inputList)

print(day2part2())