with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]
    
coordinates = {}

while 'SHOVEL' not in coordinates.keys():
    test_lines = []
    for line in lines:
        current_c = line.split(' ', 1)[0]
        if ' is at ' in line:
            x, y = line.split(' is at ', 1)[1].split(',')
            coordinates[current_c] = [int(x), int(y)]
        elif 'from' in line:
            needed_c = line.split(' from ')[1]
            if needed_c not in coordinates.keys():
                test_lines.append(line)
            else:
                dx, dy = line.split(' is ', 1)[1].split(' from ')[0].split(',')
                coordinates[current_c] = [coordinates[needed_c][0] + int(dx), coordinates[needed_c][1] + int(dy)]
        elif 'between' in line:
            needed_c1, needed_c2 = line.split(' is between ')[1].split(' and ')
            if (needed_c1 not in coordinates.keys()) or (needed_c2 not in coordinates.keys()):
                test_lines.append(line)
            else:
                coordinates[current_c] = [(coordinates[needed_c1][0] + coordinates[needed_c2][0]) // 2, (coordinates[needed_c1][1] + coordinates[needed_c2][1]) // 2]
    line = [a for a in test_lines]
    
print(coordinates['SHOVEL'])

# part 1 only, for part 2 you need to learn how to deal with not directly computable points
