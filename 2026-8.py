seed = 'thbdfwsv'
start2 = 1458
start = 1458 + 100000000000000
test_length = 14142136*2
pass_length = 16

i = 1
possible_substrings = []
while len(seed) < 14142136*2:
    current_add = seed[i-1:i+i-1]
    seed += current_add[::-1]
    i += 1
 
print(seed[start2-1:start2+pass_length-1])

# length of password on step N is 8 + sum(N) = 8 + N*(N+1)/2
# When did length become enough to grab the password? when it became more than 1458 + 16 + 100000000000000
# for which N? N = 14142136, length after previous step is 99999998250188. 1751286 digits after that is last digit of password. 
# so the solution is somewhere in the reversed string of [14142136: 14142136*2], to be precise 1751286 digits from its end 
# we can get to string that long without running out of time 

part2_answer = seed[14142136*2 - 1751286:14142136*2 - 1751286 + 16]
print(part2_answer[::-1])
