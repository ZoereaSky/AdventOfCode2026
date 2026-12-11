G = {}
def add_graph(x, y):
    global G
    if x not in G:
        G[x] = []
    if y not in G:
        G[y] = []
    G[x].append(y)
    G[y].append(x)

# Gets Manhattan distance using BFS
def distance(x, y):
    Q = [(x, 0)] # number, distance to x
    explored = [x]
    while Q != []:
        num = Q.pop(0)
        if num[0] == y:
            return num[1]
        for new in G[num[0]]:
            if new not in explored:
                explored.append(new)
                Q.append((new, num[1]+1))
    print('No path?')
    return -1

def is_middle(corners, x):
    for corner in corners:
        if distance(corner, x) != 40:
            return False
    else:
        return True

def coords(p, o0, o1):
    dx = distance(o0, o1)
    d0 = distance(p, o0)
    d1 = distance(p, o1)
    x = (d0-d1+dx)/2
    y = (d0+d1-dx)/2
    return (x,y)

file = open('input6.1.txt')
for line in file:
    ins = line.strip().split('-')
    left = int(ins[0])
    right = ins[1].split(',')
    for num in right:
        add_graph(left, int(num))
file.close()

corners = []
peninsulas = 0
for num in G:
    peninsulas += (len(G[num]) == 1)
    if len(G[num]) == 2:
        corners.append(num)
print('Peninsulas:', peninsulas)
print('Corners:', len(corners))
print('Amount of nodes:', len(G))
print('Possible resolution:', str(distance(corners[0], corners[1])+1)+'x'+str(distance(corners[1], corners[2])+1))

for num in G:
    if is_middle(corners, num):
        print('* The middle node is', num)
        break

vadd = lambda x,y: (x[0]+y[0], x[1]+y[1])
vsub = lambda x,y: (x[0]-y[0], x[1]-y[1])
vstr = lambda x: f'({x[0]}, {x[1]})'

anchors = {}
print('Coordinates from first corner, using second corner as +x and fourth corner as -y')
for num in G:
    if num in [1,2,3]:
        anchors[num] = coords(num, corners[0], corners[1])
        print(f'- {num}: {vstr(anchors[num])}')


for num in anchors:
    anchors[num] = (-anchors[num][1], -anchors[num][0])


print('Distance from expected coordinates:')
ideal = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
}
for num in anchors:
    print(f'- {num}: {vstr(vsub(anchors[num], ideal[num]))}')

u = vsub(ideal[1], anchors[1]) 
v = coords(2026, corners[0], corners[1])
vrr = (-v[1], -v[0])
print('* The coordinates of the light with ID 2026 are', vstr(vadd(u,vrr)))
#Credit: Google. a lot of google. I had the math but needed google to help formulate it.
