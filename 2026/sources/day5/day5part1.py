import re 
import math

def day5part1():
  input = open("../../inputs/day5/input.txt").read()
  buttons = input.split(" ")

  combos = []
  buildCombos(buttons, [], combos)

  results = set()

  for c in combos:
    display = 0
    for b in c:
      display = pressButton(b, display)
    results.add(display)

  return sum(results)


def buildCombos(buttons, partial, combos):
  if len(partial) <= 3 and len(partial) > 0:
    combos.append(partial)
  if len(partial) < 3:
    for b in buttons:
      buildCombos(buttons, partial + [b], combos)

def pressButton(button, display: int):
  matches = re.findall("^\\[([0-9])\\]$", button)
  if matches:
    return appendIt(matches[0], display)
  matches = re.findall("^\\[\\*([0-9])\\]$", button)
  if matches:
    return multiply(matches[0], display)
  matches = re.findall("^\\[\\/([0-9])\\]$", button)
  if matches:
    return divide(matches[0], display)
  matches = re.findall("^\\[([0-9])->([0-9])\\]$", button)
  if matches:
    n1, n2 = matches[0]
    return replace(n1, n2, display)
  if button == "[oct]":
    return octal(display)
  if button == "[bksp]":
    return backspace(display)
  
def appendIt(num: str, display: int):
  return int(str(display) + num)

def multiply(num: str, display: int):
  return display * int(num)

def divide(num: str, display: int):
  return 0 if display == 0 else math.floor(display / int(num))

def replace(num1: str, num2: str, display: int):
  return int(str(display).replace(num1, num2))

def octal(display: int):
  return int(oct(display)[2:])

def backspace(display: int):
  if len(str(display)) == 1:
    return 0
  return int(str(display)[:len(str(display))-1])


print(day5part1())