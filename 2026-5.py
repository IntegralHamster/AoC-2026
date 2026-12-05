# [1->9] [*7] [oct] [0->9] [3] [bksp] [*9] [/2] [6] - input. I'm too lazy to properly code and parse.

def one_to_nine (inp):
    return int(str(inp).replace('1','9'))
    
def zero_to_nine (inp):
    return int(str(inp).replace('0','9'))
    
def multi_nine (inp):
    if inp*9 > 9999:
        return 0
    return inp*9
    
def multi_seven (inp):
    if inp*7 > 9999:
        return 0
    return inp*7
    
def bksp (inp):
    if inp < 10:
        return 0
    else:
        return inp // 10
        
def three (inp):
    if inp == 0:
        return 3
    elif inp >= 1000:
        return inp
    else:
        return int(str(inp) + '3')
        
def six (inp):
    if inp == 0:
        return 6
    elif inp >= 1000:
        return inp
    else:
        return int(str(inp) + '6')
        
def div_by_two (inp):
    return inp // 2
    
def octal(inp):
    if int(oct(inp)[2:]) > 9999:
        return inp
    return int(oct(inp)[2:])

past_sums = []
starting_options = [0]
while True:
    current_options = []
    for option in starting_options:
        if one_to_nine(option) not in current_options:
            current_options.append(one_to_nine(option))
        if zero_to_nine(option) not in current_options:
            current_options.append(zero_to_nine(option))
        if multi_nine(option) not in current_options:
            current_options.append(multi_nine(option))
        if multi_seven(option) not in current_options:
            current_options.append(multi_seven(option))
        if bksp(option) not in current_options:
            current_options.append(bksp(option))
        if three(option) not in current_options:
            current_options.append(three(option))
        if six(option) not in current_options:
            current_options.append(six(option))
        if octal(option) not in current_options:
            current_options.append(octal(option))
        if div_by_two(option) not in current_options:
            current_options.append(div_by_two(option))
    starting_options = [i for i in current_options]
    print(sum(starting_options))
    if sum(starting_options) in past_sums:
        break
    else:
        past_sums.append(sum(starting_options))
        
print(past_sums[2], past_sums[-1])
