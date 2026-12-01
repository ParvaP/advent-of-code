from icecream import ic

with open('./data/01_input.txt','r') as f:
    data = f.readlines()

values = [int(i) for i in data]
top_three = [values[0], values[1], values[2]]

counts = dict()
result = 1

def sort_top_three():
    for i in top_three:
        if i not in counts:
            counts[i] = 0
    top_three.sort(key=lambda x: counts[x])

for i in values:
    if i in counts:
        counts[i] += 1
    else:
        counts[i] = 1

    sort_top_three()
    if counts.get(i) > counts.get(top_three[0]):
        if i in top_three:
            ic(f"{i} is already in top_three")
        else:
            old_count = counts.get(top_three[0])
            new_count = counts.get(i)
            ic(f"Replacing {top_three[0]}:{old_count} count with {i}:{new_count}")
            top_three.remove(top_three[0])
            top_three.append(i)
            ic(top_three)

result = int(top_three[0]) * int(top_three[1]) * int(top_three[2])
print(result)