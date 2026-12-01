with open('./data/03_input.txt','r') as f:
    data = f.readlines()

data = [i[0:len(i)-1] for i in data]

# Find highest number that is not the final char
# Find second highest number after first
total = 0
for i in data:
    highest_num_idx = 0
    for j in range(0,len(i)-1):
        highest_num_idx = j if int(i[j]) > int(i[highest_num_idx]) else highest_num_idx
    highest_after_first = highest_num_idx + 1
    for j in range(highest_num_idx + 2,len(i)):
        highest_after_first = j if int(i[j]) > int(i[highest_after_first]) else highest_after_first
    print(f'{i[highest_num_idx]}{i[highest_after_first]}')
    total += int(i[highest_num_idx])*10 + int(i[highest_after_first])
print()
print(total)
