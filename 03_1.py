from icecream import ic

with open('./data/03_input.txt','r') as f:
    data = f.readlines()

# ic(data)

# data = '''#####
# #####
# #####
# #####
# #####'''.splitlines()


tree_points = set()
num_squares = 0

def check_cols(col:int) -> list:
    for i in tree_points:
        if i[0] == col:
            yield i[1]

def check_rows(row:int) -> list:
    for i in tree_points:
        if i[1] == row:
            yield i[0]

for row in range(len(data)):
    ic(data[row])
    for col in range(len(data[row])):
        if data[row][col] == '#':
            tree_points.add((col,row))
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

ic(num_squares)