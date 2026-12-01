from operator import itemgetter

with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]
        
counts2 = sorted([[int(j), lines.count(j)] for j in set(lines)], key=itemgetter(1), reverse = True)

print(counts2[0][0] * counts2[1][0] * counts2[2][0])
print(counts2[-1][0] * counts2[-2][0] * counts2[-3][0])
