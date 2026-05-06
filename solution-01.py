#!/usr/bin/python3

inputFile = open("./day1-input.txt","r")

comboSteps = []
for item in inputFile:
  comboSteps.append(item)

# Part 1
num=50
password = 0
for step in comboSteps:
  if step[0] == "R":
    num += int(step[1:])
  else:
    num -= int(step[1:])
  while num > 99:
    num -= 100
  while num < 0:
    num += 100
  if num == 0:
    password += 1
print("Part 1 password:",password)
# Part 2
num=50
password = 0
#print(num, password)
for step in comboSteps:
#  print(step)
#  wait = input("Press <ENTER>")
  adj = False
  if step[0] == "R":
    num += int(step[1:])
  else:
    num -= int(step[1:])
  while num > 99:
    num -= 100
    password += 1
    adj = True
  while num < 0:
    num += 100
    password += 1
    adj = True
  if num == 0 and adj == False:
    password += 1
#  print(num, password)
print("Part 2 password:",password)
