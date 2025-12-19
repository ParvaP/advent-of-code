with open('./data/02_input.txt','r') as f:
    ids = f.read()

ids = ids.split(',')

def check_invalid(num: int) -> bool:
    x = str(num)

    if len(x)%2 == 1:
        return False
    else:
        for i in range(0, len(x)//2):
            if x[i] != x[len(x)//2 + i]:
                return False

    return True

total = 0

for pair in ids:
    split_pairs = pair.split('-')
    id1 = int(split_pairs[0])
    id2 = int(split_pairs[1])

    for i in range(id1,id2+1):
        if check_invalid(i):
            total += i
            print(i)

print(total)