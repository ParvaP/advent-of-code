with open('./data/02_input.txt','r') as f:
    ids = f.read()

ids = ids.split(',')

def check_invalid(num: int) -> bool:
    x = str(num)

    #i = num values in group
    for i in range(1,len(x)//2+1):
        if len(x)%i == 0:
            if x[0:i]*(len(x)//i) == x:
                return True

    return False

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