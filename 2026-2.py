with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]
        
st = 'r'
steps = 0
for i in lines[0]:
    steps += 'roygbv'.index(i) - 'roygbv'.index(st)  + 6 * ('roygbv'.index(i) <= 'roygbv'.index(st))
    st = i
    
print(steps, 6*len(lines[0]) + 25 - 6*len(set(lines[0])))
