from icecream import ic

with open('./data/03_input.txt','r') as f:
    data = f.readlines()

# ic(data)

data = '''.#...
....#
.....
#....
...#.'''.splitlines()

total_squares = 0

MAX_H = len(data)
MAX_W = len(data[0])
MAX_SL = min(MAX_H,MAX_W)

for side_len in range(2,MAX_SL):
    for row in range(MAX_H-side_len):
        for col in range(MAX_W-side_len):
            

    

ic(total_squares)