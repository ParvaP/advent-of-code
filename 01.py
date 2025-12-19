with open('./data/01_input.txt','r') as f:
    code = f.readlines()

start = 50
output = 0
for i in code:
    if i[0] == 'L':
        start -= int(i[1:])
        start = start%100
    if i[0] == 'R':
        start += int(i[1:])
        start = start%100

    if start == 0:
        output += 1

print(output)