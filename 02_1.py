from icecream import ic

values_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

with open('./data/02_input.txt','r') as f:
    data = f.readlines()[0]

ic(data)

distance = 0
curr = 0

for i in data:
    next = values_dict.get(i)
    distance += 6 if curr == next else 6-curr+next if curr > next else next-curr
    ic(f"curr: {curr}, next: {next}, distance: {distance}")
    ic(6 if curr == next else 6-curr+next if curr > next else next-curr)
    curr = next

result = distance

print(result)