import numpy as np

data = np.loadtxt("day01/day01.txt", dtype=int)
score = dict.fromkeys(data, 0)

for i in data:
  x = score.get(i)
  y = x + 1
  score[i] = y

sort = dict(sorted(score.items(), key=lambda item: item[1], reverse=True))

### PART 1

most_first, most_second, most_third = list(sort)[0], list(sort)[1], list(sort)[2]
most_firstv, most_secondv, most_thirdv = list(sort.values())[0], list(sort.values())[1], list(sort.values())[2]

solution = most_first * most_second * most_third

print("Most Common ID: ")
print(most_firstv, most_first)
print(most_secondv, most_second)
print(most_thirdv, most_third)

print("solution: ", solution)

print("----------------------------------")

### PART 2

least_first, least_second, least_third = list(sort)[-1], list(sort)[-2], list(sort)[-3]
least_firstv, least_secondv, least_thirdv = list(sort.values())[-1], list(sort.values())[-2], list(sort.values())[-3]

solution = least_first * least_second * least_third

print("Least Common ID: ")
print(least_firstv, least_first)
print(least_secondv, least_second)
print(least_thirdv, least_third)

print("solution: ", solution)

