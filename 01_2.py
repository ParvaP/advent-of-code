from icecream import ic

with open('./data/01_input.txt','r') as f:
    data = f.readlines()

values = [int(i) for i in data]

seen = list()
counts = dict()

for i in values:
    if i in counts:
        counts[i] += 1
    else:
        counts[i] = 1
        seen.append(i)

    seen.sort(key=lambda x: counts[x])

ic(seen)

result = seen[0] * seen[1] * seen[2]
print(result)