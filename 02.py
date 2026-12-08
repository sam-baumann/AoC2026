with open("inputs/02.txt") as f:
    programs = [x.strip() for x in f.readlines()]

def next_x(x, cur):
    seq = [y for y in 'roygbv']
    index_of_cur = seq.index(cur)
    index_of_x = seq.index(x)

    if index_of_cur >= index_of_x:
        index_of_cur -= len(seq)

    return index_of_x - index_of_cur

def program_counts(program):
    counts = {}
    for instruction in program:
        counts[instruction] = counts.get(instruction, 0) + 1

    return counts

for program in programs:
    cur = 'r'
    count = 0
    for instruction in program:
        count += next_x(instruction, cur)
        cur = instruction

    cur = 'r'
    counts = program_counts(program)
    pt2_count = 0
    #for every r in the program, you can jump forward 6, then you can jump to the furthest (v) for another 5 and to every v for another 6 and so on. The transitions are the part to keep track of 
    for color in 'rvbgyo':
        if (color != cur or (color == 'r' and cur == 'r')) and counts.get(color, 0) != 0:
            pt2_count += next_x(color, cur) 
            print(f'adding next_x: {next_x(color, cur)}')
            cur = color
        pt2_count += (counts.get(color, 1) - 1) * 6
        print(f'adding color {color} counts {(counts.get(color, 1) - 1) * 6}')


    print(count)
    print(pt2_count)
    print()
