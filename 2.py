with open("input.txt") as f:
    text = f.read()

waypoints = "roygbv"

def distance_calc(input):
  start = 0 
  distance = 0
  for i in input:
    index_letter_position = waypoints.index(i)
    jump = (index_letter_position - start - 1) % len(waypoints) + 1
    distance += jump
    start = index_letter_position
  return distance

print("Part 1:", distance_calc(text))

rearranged = "".join(sorted(text, key="rvbgyo".index))

print("Part 2:", distance_calc(rearranged))