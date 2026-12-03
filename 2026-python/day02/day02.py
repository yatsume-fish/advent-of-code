with open("day02/day02.txt", "r", encoding="utf-8") as file:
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
x = 1
map = list(waypoints*x)

# Get number of instructions

valid_moves = dict.fromkeys(program, 0)

for i in program:
  valid_moves[i] = valid_moves.get(i) + 1


sorted_program = []


running = True
while running:
    distances = {}
    for i in valid_moves.keys():
        step_temp = 0
        checking = True
        while checking:
            step_temp += 1
            distances[i] = step_temp

            if map[step_temp] == i:
                break
                    
            if step_temp == len(map) - 1: # Extends the map as long as needed
                x += 1
                map = list(waypoints*x)

    distances = dict(sorted(distances.items(), key=lambda item: item[1], reverse=True))

    sorted_program.append(list(distances)[0])

    valid_moves[list(distances)[0]] = valid_moves.get(list(distances)[0]) - 1

    if valid_moves.get(list(distances)[0]) == 0:
        valid_moves.pop(list(distances)[0])

    if not valid_moves:
        break



step = 0
index = 0
x = 1
map = list(waypoints*x)

stepping = True
while stepping: 
    step += 1
    
    # print info about each step
    
    if sorted_program[index] == map[step]:
        index += 1

    if index == len(sorted_program): # ends the loop at the end of the sorted_program
        break

    if step == len(map) - 1: # Extends the map as long as needed
        x += 1
        map = list(waypoints*x)

print(sorted_program)
print("solution:", step)
