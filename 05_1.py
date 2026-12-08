from icecream import ic

with open('./data/05_input.txt','r') as f:
    data = f.readlines()

data = data[0].split()

ic(data)

seen = set()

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

curr_start = 0
for i in data:
    curr_i = curr_start
    curr_i = use_operation(i, curr_i)
    # if curr_i in seen: # Already did calcs for this value
    #     continue
    seen.add(curr_i)
    for ii in data:
        curr_ii = curr_i
        curr_ii = use_operation(ii, curr_ii)
        # if curr_ii in seen: # Already did calcs for this value
        #     continue
        seen.add(curr_ii)
        for iii in data:
            curr_iii = curr_ii
            curr_iii = use_operation(iii, curr_iii)
            # if curr_iii in seen: # Already did calcs for this value
            #     continue
            seen.add(curr_iii)

total = 0

for i in seen:
    total += i
ic(total)