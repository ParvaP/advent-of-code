from icecream import ic

with open('./data/04_2_input.txt','r') as f:
    data = f.readlines()

CHAR_MAP = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

total_lens = 0

for s in data:
    labelled_chars = [[] for i in range(6)]
    for idx_c, c in enumerate(s):
        if c in CHAR_MAP:
            labelled_chars[CHAR_MAP.get(c)].append(idx_c)
    for pattern_len in range(1,len(s)+1):
        unique_positions = set()
        flag = False
        for c_li in labelled_chars:
            tmp = set()
            for c_idx in c_li:
                tmp.add(c_idx%pattern_len)
            if not tmp.isdisjoint(unique_positions): # There is overlap
                flag = True
            unique_positions.update(tmp)
        if not flag:
            total_lens += pattern_len
            break

ic(total_lens)