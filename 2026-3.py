with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]
        
trees = {}
trees2 = []
for y in range(len(lines)):
    for x in range(len(lines[0])):
        if lines[y][x] == '#':
            trees2.append([y, x])
            if y not in trees.keys():
                trees[y] = [x]
            else:
                trees[y].append(x)
                
square_count = 0
for y in trees.keys():
    if len(trees[y]) == 1 or y == max(list(trees.keys())):
        continue
    else:
        for x1 in trees[y]:
            if x1 == max(trees[y]):
                continue
            else:
                for x2 in trees[y][trees[y].index(x1)+1:]:
                    if y + (x2 - x1) not in trees.keys():
                        continue
                    elif x2 in trees[y+x2-x1] and x1 in trees[y+x2-x1]:
                        square_count += 1
print(square_count)

square_count2 = 0
for corner1 in trees2:
    if trees2.index(corner1) == len(trees2) - 1:
        continue
    for corner2 in trees2[trees2.index(corner1)+1:]:
        if not((corner1[0] < corner2[0]) and corner1[1] < corner2[1]):
            continue
        else:
            shift0 = corner2[0] - corner1[0]
            shift1 = corner2[1] - corner1[1]
            corner3 = [corner1[0] + shift1, corner1[1] - shift0]
            corner4 = [corner3[0] + shift0, corner3[1] + shift1]
            if corner3 in trees2 and corner4 in trees2:
                square_count2 += 1
print(square_count + square_count2)
