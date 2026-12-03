with open("2025-python/day01/day01.txt", "r", encoding="utf-8") as file:
    raw = file.read()

moves = raw.splitlines()

circle = list(range(100))

index = 50
counter = 0


for i in moves:
    position = int(index % 100)
    
    steps = int(i[1:])
    
    #print("current:", position, "+", i[0], "steps:", steps)
    
    if i[0] == "R":
        index += steps

    elif i[0] == "L":
        index -= steps

    if position == 0:
        counter += 1


print("stopping on 0 =", counter)
print("---------------")

## PART 02

index = 50
counter = 0
walk = 0

for i in moves:
    position = int(index % 100)
    
    index = position

    steps = int(i[1:])
    
    # print("current:", position, "+", i[0], "steps:", steps)
    for j in range(steps):
      if i[0] == "R":
          index += 1

      elif i[0] == "L":
          index -= 1

        # print(index % 100)
      if index % 100 == 0:
        counter += 1

print("crossing over 0 =", counter)