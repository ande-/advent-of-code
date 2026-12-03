import operator

def day1part1(max):
  input = open("../../inputs/day1/input.txt")

  dict = {}

  for x in input:
    if x in dict:
      dict[x] = dict[x] + 1
    else:
      dict[x] = 1

  sl = list(sorted(dict.items(), key=operator.itemgetter(1)))

  count = 0
  product = 1
  while count < 3:
    index = len(sl) - 1 - count if max else count
    val = int(sl[index][0])
    product *= val
    count += 1

  return product


print(day1part1(True))