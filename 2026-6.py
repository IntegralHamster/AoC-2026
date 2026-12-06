with open('input.txt') as f:
    lines = [line.strip() for line in f.readlines()]
    

def adding_node(nodeset, x, y):
    if x not in nodeset.keys():
        nodeset[x] = [y]
    elif y not in nodeset[x]:
        nodeset[x].append(y)
    if y not in nodeset.keys():
        nodeset[y] = [x]
    elif x not in nodeset[y]:
        nodeset[y].append(x)
    return
    
nodes = {}
for line in lines:
    a,b = line.split('-')
    vis = b.split(',')
    for node in vis:
        adding_node(nodes, int(a), int(node))
        
corners = []
for key in nodes.keys():
    if len(nodes[key]) == 2:
        corners.append(key)
print(corners)

def corner_crawling(nodes, corner):  
    corner_distance = {}
    corner_distance[corner] = 0
    dist = 1
    currently_checking = [corner]
    while True:
        currently_checking2 = []
        for node in currently_checking:
            for pos in nodes[node]:
                if pos not in corner_distance.keys():
                    currently_checking2.append(pos)
                    corner_distance[pos] = dist
        if len(currently_checking2) == 0:
            return(corner_distance, dist)
        dist += 1
        currently_checking = [j for j in currently_checking2]
        
corner0, max_dist = corner_crawling(nodes, corners[0])
corner1, max_dist = corner_crawling(nodes, corners[1])
corner2, max_dist = corner_crawling(nodes, corners[2])
corner3, max_dist = corner_crawling(nodes, corners[3])

keys0 = [k for k, v in corner0.items() if v == max_dist // 2]
keys1 = [k for k, v in corner1.items() if v == max_dist // 2]
keys2 = [k for k, v in corner2.items() if v == max_dist // 2]

print(list(set(keys0) & set(keys1) & set(keys2))[0])

# Part 2.
# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

print(corner0[1], corner0[2], corner0[3], corner0[2026])
print(corner1[1], corner1[2], corner1[3], corner1[2026])
print(corner2[1], corner2[2], corner2[3], corner2[2026]) 
print(corner3[1], corner3[2], corner3[3], corner3[2026])

# 31 42 45 38
# 49 38 35 42
# 17 64 13 26
# 63 16 67 54
# This is for my output. The distance to a point from opposite diagonally corners should sum to max distance:
# We can see here that corners 0/1 and 2/3 are opposite.
# Let's take a look at corners 0 and 2. They are adjacent. Distance to any point from them is x_distance + y_distance, but one of them is same since they are on same edge.
# So for point 1 difference of distance is 14, while edge is 40. That means that the distances along that axis are 27 and 13, so last axis is 4.
# So distances to point 1 are [27, 4] [13, 36] [13, 4] [27, 36].
# Point 2 - [9, 33] [31,7] [31, 33] [9, 7]
# Point 3 - [36, 9] [4, 31] [4, 9] [36, 31]
# The correct orientation is one where differences in 'true' coordinates all line up. This is corner0. 
# Coordinates are (corner0_x + 20, corner0_x + 26)
# For point 2026 coordinates are [26, 12] [14, 28] [14, 12] [26, 28].
# By adding 20 and 26 the true coordinates are [46, 38]
