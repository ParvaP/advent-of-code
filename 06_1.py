from icecream import ic

with open('./data/06_input.txt','r') as f:
    data = f.readlines()

connections = dict()

for i in data:
    split_1 = i.split('-')
    start = int(split_1[0])
    if start not in connections:
        connections[start] = list()
    endpoints = [int(x) for x in split_1[1].split(',')]
    connections[start].extend(endpoints)
    for i in endpoints:
        if i not in connections:
            connections[i] = list()
        connections[i].append(start)

ic(connections)

for node in connections:
    if len(connections.get(node)) == 2:
        corner = node
        break

seen = set()

square_sideLength = int(len(connections)**0.5)

pointers = list()
curr = corner
ic(square_sideLength)

for i in range(square_sideLength//2):
    ic(curr)
    seen.add(curr)
    for endpoint in connections.get(curr):
        if endpoint not in seen:
            seen.add(endpoint)
            pointers.append(endpoint)
    ic(seen)
    ic(pointers)

    matching = list(set(connections.get(pointers[0])) & set(connections.get(pointers[1])))

    ic(matching)
    for i in matching:
        ic(i, i in seen)
        if i not in seen:
            curr = i
    ic(curr)
    pointers = list()

print(curr)