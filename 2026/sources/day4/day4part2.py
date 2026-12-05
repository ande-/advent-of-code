def day4part2():
  input = open("../../inputs/day4/input.txt")
  barcode = []
  for x in input:
    barcode += list(x.strip())
  for i in range(1, len(barcode)):
    slice = barcode[0:i]
    if testValidity(slice, barcode, i):
      return i


def testValidity(slice, barcode, interval):
  for i in range(0, len(slice)):
    index = i 
    seenColor = None
    while index < len(barcode):
      testColor = slice[i]
      realColor = barcode[index]
      if not testColor == "?":
        if not realColor == "?" and not testColor == realColor:
          return False
      elif testColor == "?": 
        if not seenColor:
          if not realColor == "?":
            seenColor = realColor
        elif not seenColor == realColor and not realColor == "?":
          return False
      index += interval
  return True

print(day4part2())
