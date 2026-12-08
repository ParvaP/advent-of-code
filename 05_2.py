from icecream import ic
from collections import deque

with open('./data/05_input.txt','r') as f:
    data = f.readlines()

data = data[0].split()

ic(data)

def use_operation(button: str, current: int):
    cleaned = button.strip('[]')
    if cleaned == 'bksp':
        if current < 10:
            return 0
        else:
            return int(str(current)[0:len(str(current))-1])
    elif cleaned == 'oct':
        return int(f"{current:o}")
    elif len(cleaned) == 1:
        if current == 0:
            return int(cleaned)
        else:
            return current*10 + int(cleaned)
    elif len(cleaned) == 2:
        if cleaned[0] == '*':
            return current*int(cleaned[1])
        else:
            return current//int(cleaned[1])
    elif cleaned[1] == '-':
        return int(str(current).replace(cleaned[0], cleaned[-1]))
    
    return -1


seen = set()
q = deque()
total = 0

q.append(0)

while len(q) > 0:
    curr = q.pop()
    for button in data:
        result = use_operation(button, curr)
        if result not in seen and result < 10000:
            seen.add(result)
            q.append(result)
    ic(len(q), len(seen))

for i in seen:
    total += i
ic(total)