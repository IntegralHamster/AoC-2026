from operator import itemgetter

with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]
    
counts = {}
for i in lines:
    if int(i) not in counts.keys():
        counts[int(i)] = lines.count(i)
        
counts2 = [[j, counts[j]] for j in counts.keys()]
counts2 = sorted(counts2, key=itemgetter(1), reverse = True)

print(counts2[0][0] * counts2[1][0] * counts2[2][0])
print(counts2[-1][0] * counts2[-2][0] * counts2[-3][0])
