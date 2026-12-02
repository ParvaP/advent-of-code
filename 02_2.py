from icecream import ic

values_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

with open('./data/02_input.txt','r') as f:
    data = f.readlines()[0]

ic(data)

distance = 0
reversed_waypoints = 'r'+'oygbv'[::-1]
values_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
pool = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

for i in data:
    pool[i] += 1

ic(pool)

curr = 'r'

calc_distance = lambda curr, next: 6 if curr == next else 6-curr+next if curr > next else next-curr


for i in reversed_waypoints:
    next = i
    if pool.get(i) > 0:
        distance += calc_distance(curr = values_dict.get(curr),next = values_dict.get(next))
        curr = next
        distance += (pool.get(i)-1)*6

print(distance)

# 5430 too low
# 5431 too low