nputLines = []
with open("input3.txt", "r") as data:
	for t in data:
		nputLines.append(t)

TreeSet = set()
Width = len(nputLines[0])
Height = len(nputLines)

for y, u in enumerate(nputLines):
	for x, c in enumerate(u):
		if c == "#":
			TreeSet.add((x,y))

Part1Answer = 0
Part2Answer = 0
for x, y in TreeSet:
	DistanceLeft = Width - x
	DistanceDown = Height - y
	MaxSquare = min(DistanceLeft, DistanceDown)
	for s in range(1, MaxSquare):
		A, B, C, D = (x,y), (x+s,y), (x,y+s), (x+s,y+s)
		SquareSet = set((A,B,C,D))
		CheckSet = SquareSet & TreeSet
		if len(CheckSet) == 4:
			Part1Answer += 1
			Part2Answer += 1
	for dx in range(1, DistanceLeft):
		for dy in range(1, DistanceDown):
			if y+dy+dx >= Height:
				break
			A, B, C, D = (x,y), (x+dx, y+dy), (x+dx-dy,y+dy+dx), (x-dy, y+dx)
			SquareSet = set((A,B,C,D))
			CheckSet = SquareSet & TreeSet
			if len(CheckSet) == 4:
				Part2Answer += 1

print(f"{Part1Answer = }")
print(f"{Part2Answer = }")

#Credit: Google. Most of this I used math I already knew for. Used google to look up how to formulate it and find out what enumerate means.
