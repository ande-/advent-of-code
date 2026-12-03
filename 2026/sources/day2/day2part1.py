
colorInts = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
distanceKey = [1, 2, 3, 4, 5, 6]

def day2part1():
  input = open("../../inputs/day2/input.txt").read()
  inputList = ["r"] + list(input)
  return findDist(inputList)

def findDist(inputList):
  dist = 0
  for i in range(0, len(inputList)-1):
    current = inputList[i]
    next = inputList[i+1]
    nextInt = colorInts[next] - 1
    currentInt = colorInts[current]
    index = (nextInt - currentInt)
    leg = distanceKey[index % len(distanceKey)]
    
    dist += leg

  return dist


print(day2part1())