with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]
        
def line_splitting(inp, length):
    if len(inp) % length != 0:
        inp = inp + '?'* (length - len(inp) % length)
    return [inp[i:i+length] for i in range(0, len(inp), length)]
    
def split_check(split):
    for i in range(len(split[0])):
        letters = []
        for string in split:
            if string[i] not in letters:
                letters.append(string[i])
            if len(letters) == 3 or (len(letters) == 2 and '?' not in letters):
                return 0
    return len(split[0])
    
answers = 0
real_input = ''
for line in lines:
    real_input += line
    for subl in range(len(line)):
        test_split = line_splitting(line, subl+1)
        if split_check(test_split) != 0:
            answers += split_check(test_split)
            break

for subl in range(len(real_input)):
    test_split = line_splitting(real_input, subl+1)
    if split_check(test_split) != 0:
        print(answers, split_check(test_split))
        break
