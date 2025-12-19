with open('./data/01_input.txt','r') as f:
    code = f.readlines()

curr = 50
output = 0
for i in code:
    letter = i[0]
    value = int(i[1:])
    print('start curr',curr)
    print('start output',output)

    if letter == 'L':
        if curr == 0:
            output -= 1
        curr -= value
        output -= curr//100
        curr = curr%100
        output += 1 if curr == 0 else 0
    if letter == 'R':
        curr += value
        output += curr//100
        curr = curr%100
    print('letter',letter)
    print('value',value)
    print('end curr',curr)
    print('end output',output)
    print('-'*50)

print(output)