with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]

grid = []
for line in lines:
    gridline = [ch for ch in line]
    grid.append(gridline)

def check_north(grid_inp, y, x):
    if y == 0:
        return '#'
    elif grid_inp[y-1][x] in ['#', '-', 'L', 'J']:
        return '#'
    else:
        return grid_inp[y-1][x]
        
def check_south(grid_inp, y, x):
    if y == len(grid) - 1:
        return '#'
    elif grid_inp[y+1][x] in ['#', '-', 'F', '7']:
        return '#'
    else:
        return grid_inp[y+1][x]
        
def check_west(grid_inp, y, x):
    if x == 0:
        return '#'
    elif grid_inp[y][x-1] in ['#', '|', 'J', '7']:
        return '#'
    else:
        return grid_inp[y][x-1]
        
def check_east(grid_inp, y, x):
    if x == len(grid[y]) - 1:
        return '#'
    elif grid_inp[y][x+1] in ['#', '|', 'F', 'L']:
        return '#'
    else:
        return grid_inp[y][x+1]
 
not_it = ['#', '.']
while True:
    new_placements = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == '.':
                # north south west east
                adjacents = [check_north(grid, y, x), check_south(grid, y, x), check_west(grid, y, x), check_east(grid, y, x)]
                if adjacents.count('#') == 2:
                    new_placements += 1
                    if adjacents[0] != '#' and adjacents[1] != '#':
                        grid[y][x] = '|'
                    elif adjacents[0] != '#' and adjacents[2] != '#':
                        grid[y][x] = 'J'
                    elif adjacents[0] != '#' and adjacents[3] != '#':
                        grid[y][x] = 'L'
                    elif adjacents[2] != '#' and adjacents[3] != '#':
                        grid[y][x] = '-'
                    elif adjacents[1] != '#' and adjacents[2] != '#':
                        grid[y][x] = '7'
                    elif adjacents[1] != '#' and adjacents[3] != '#':
                        grid[y][x] = 'F'
                elif adjacents.count('#') + adjacents.count('.') == 2:
                    new_placements += 1
                    if adjacents[0] not in not_it and adjacents[1] not in not_it:
                        grid[y][x] = '|'
                    elif adjacents[0] not in not_it and adjacents[2] not in not_it:
                        grid[y][x] = 'J'
                    elif adjacents[0] not in not_it and adjacents[3] not in not_it:
                        grid[y][x] = 'L'
                    elif adjacents[2] not in not_it and adjacents[3] not in not_it:
                        grid[y][x] = '-'
                    elif adjacents[1] not in not_it and adjacents[2] not in not_it:
                        grid[y][x] = '7'
                    elif adjacents[1] not in not_it and adjacents[3] not in not_it:
                        grid[y][x] = 'F'
    if new_placements == 0:
        break
    
price_dict = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
total_price = 0
for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] not in not_it:
            total_price += price_dict[grid[y][x]] * (1 + y + 1000*x)
            
print(total_price)
