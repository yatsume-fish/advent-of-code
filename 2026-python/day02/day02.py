with open("day02/test.txt", "r", encoding="utf-8") as file:
    raw = file.read()

program = list(raw)

waypoints = "roygbv"

x = 1
map = list(waypoints*x)

step = 0 # current map position & total steps taken
index = 0 # current program position

print("instructions lenght:",len(program))

### PART 1

running = True
while True:
    # print info about each step
    # print("current pos:", map[step], "destination:", program[index], index,  "total steps:", step)

    step += 1

    if program[index] == map[step]:
        index += 1

    if index == len(program) - 1: # ends the loop at the end of the program
        break

    if step == len(map) - 1: # Extends the map as long as needed
        x += 1
        map = list(waypoints*x)


print("solution:", step)
print("-----------------------------------------")

### PART 2

# Resets variables
step = 0
index = 0
x = 1
map = list(waypoints*x)

# Get number of instructions

valid_moves = dict.fromkeys(program, 0)

for i in program:
  x = valid_moves.get(i)
  y = x + 1
  valid_moves[i] = y

print(valid_moves)

running = True
while True:

    
    step += 1
    
    if program[index] == map[step]:
        index += 1

    if index == len(program) - 1: # ends the loop at the end of the program
        break

    if step == len(map) - 1: # Extends the map as long as needed
        x += 1
        map = list(waypoints*x)