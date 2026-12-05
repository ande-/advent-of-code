def day4part1():
  input = open("../../inputs/day4/input.txt")
  barcodes = []
  for x in input:
    barcodes.append(list(x.strip()))

  total = 0

  for barcode in barcodes:
    total += instructionsPerBarcode(barcode)

  return total


def instructionsPerBarcode(barcode):
  # gather the possible letters 
  colors = set()
  for i in barcode:
    if not i == "?":
      colors.add(i)

  # handle simple cases
  if not colors or len(colors) == 1:
    return 1

  # generate possible sequences
  combos = []
  buildOptions(barcode, 0, colors, combos)

  minWorkingInterval = len(barcode) 

  for opt in combos:
    for interval in range(1, len(opt)):
      # generate test string
      slice = opt[0:interval]
      tester = []
      while len(tester) <= len(barcode):
        tester += slice

      #compare
      valid = True
      for i in range(0, len(barcode)):
        if not barcode[i] == "?" and not barcode[i] == tester[i]:
          valid = False
      if valid:
        if (interval < minWorkingInterval):
          minWorkingInterval = interval

  return minWorkingInterval  

      
def buildOptions(str, i, colors, combos):
  if i >= len(str):
    combos.append(str)
  else:
    for c in colors:
      skip = 0
      while i+skip < len(str) and not str[i+skip] == "?": 
        skip += 1
      if i+skip > len(str): 
        combos.append(str)
        break
      newstr = list(str)
      if i+skip == len(str):
        newstr += c
      else:
        newstr[i+skip] = c
      buildOptions(newstr, i+skip+1, colors, combos)


print(day4part1())