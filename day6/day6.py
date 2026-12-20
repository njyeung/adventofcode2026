import math
import numpy as np

class Node:
    def __init__(self, number):
        self.number = number
        self.neighbors = set()

    def add_neighbor(self, node):
        self.neighbors.add(node.number)
    
    def are_neighbors(self, node):
        if node.number in self.neighbors or self.number in node.neighbors:
            return True
        return False
    
    def num_neighbors(self):
        return len(self.neighbors)

    def __str__(self):
        return f"{self.number}"
    def __repr__(self):
        return f"{self.number}"

with open("input.txt", "r") as f:
    content = f.read()

# the input is goofy...
nodes = {}
lines = content.split("\n")
# create the nodes (some show up twice so just let the GC do its thing)
for line in lines:
    number, neighbors = line.split("-")
    neighbors = neighbors.split(",")
    nodes[number] = Node(number)
    for i in neighbors:
        nodes[i] = Node(i) 

print("nodes created")

# go through again and add neighbors
for line in lines:
    number, neighbors = line.split("-")
    neighbors = neighbors.split(",")
    for i in neighbors:
        nodes[number].add_neighbor(nodes[i])
        nodes[i].add_neighbor(nodes[number])

# ok now build the 2d array...
n = int(math.sqrt(len(nodes)))
arr = [[None] * n for _ in range(n)]
seen = set()
for key in nodes:
    # found a corner
    if nodes[key].num_neighbors() == 2:
        arr[0][0] = nodes[key]
        seen.add(key)
        
        # now just walk the border... yes theres duplicated code here.
        for i in range(1, n):
            for neighbor_num in arr[0][i-1].neighbors:
                if nodes[neighbor_num].num_neighbors() <= 3 and neighbor_num not in seen:
                    arr[0][i] = nodes[neighbor_num]
                    seen.add(neighbor_num)
                    break
        for i in range(1, n):
            for neighbor_num in arr[i-1][n-1].neighbors:
                if nodes[neighbor_num].num_neighbors() <= 3 and neighbor_num not in seen:
                    arr[i][n-1] = nodes[neighbor_num]
                    seen.add(neighbor_num)
                    break
        for i in range(n-2, -1, -1):
            for neighbor_num in arr[n-1][i+1].neighbors:
                if nodes[neighbor_num].num_neighbors() <= 3 and neighbor_num not in seen:
                    arr[n-1][i] = nodes[neighbor_num]
                    seen.add(neighbor_num)
                    break
        for i in range(n-2, 0, -1):
            for neighbor_num in arr[i+1][0].neighbors:
                if nodes[neighbor_num].num_neighbors() <= 3 and neighbor_num not in seen:
                    arr[i][0] = nodes[neighbor_num]
                    seen.add(neighbor_num)
                    break
        break

print("filled in the edges")

# now we can fill in the insides relatively easily
for i in range(1, n-1):
    for j in range(1, n-1):
        # erm this should have 1 item in it
        (num,) = arr[i-1][j].neighbors & arr[i][j-1].neighbors - seen
        arr[i][j] = nodes[num]
        seen.add(num)

print(arr[n//2][n//2])


df = np.array(arr)

test0 = df
test1 = np.flip(df, axis=0)
test2 = np.flip(df, axis=1)
test3 = np.rot90(df, k=1)
test4 = np.rot90(df, k=2)
test5 = np.rot90(df, k=3)
test6 = np.rot90(np.flip(df, axis=0), k=1)
test7 = np.rot90(np.flip(df, axis=0), k=3)

grids = [ test0, test1, test2, test3, test4, test5, test6, test7 ]

for grid in grids:
    for i in range(len(grid)):
        for j in range(len(grid)):
            if grid[i][j].number == '1':
                offsetx = i - 47
                offsety = j - 30
                try:
                    if grid[29 + offsetx][59 + offsety].number == '2':
                        if grid[56 + offsetx][35 + offsety].number == '3':
                            for ni in range(len(grid)):
                                for nj in range(len(grid)):
                                    if grid[ni][nj].number == '2026':
                                        print(ni - offsetx, nj - offsety)
                except IndexError:
                    pass

