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

for x,y in [(1,0), (0,1), (-1,0), (0,-1)]: print(x,y)

exit()

def check_cols(col:int) -> list:
    for i in tree_points:
        if i[0] == col:
            yield i[1]

def check_rows(row:int) -> list:
    for i in tree_points:
        if i[1] == row:
            yield i[0]

def rotate(type:int, point:tuple) -> tuple:
    if type == 0:
        return point
    if type == 1:
            return (-1*point[1],point[0])
    if type == 2:
            return (point[1],-1*point[0])
    if type == 3:
            return (-1*point[0],-1*point[1])

for rotation in range(0,4):
    tree_points = set()
    num_squares = 0
    for row in range(len(data)):
        for col in range(len(data[row])):
            if data[row][col] == '#':
                tree_points.add(rotate(type=rotation, point=(col,row)))
                ic(col,row)

    ic(tree_points)

    for point in tree_points:
        for same_col in check_cols(point[0]):
            distance = abs(point[1] - same_col)
            if distance > 0: # so it doesn't consider itself
                for same_row in check_rows(point[1]):
                    if abs(point[0] - same_row) == distance:
                        if (same_row,same_col) in tree_points:
                            num_squares += 1

    #Fix num_squares
    num_squares /= 4 # Counts a square for each point in the square, also not using integer div because I want to know if there is a bug
    total_squares += num_squares


ic(total_squares)