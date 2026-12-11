with open("input11.txt") as file:
	lines = file.read().splitlines()

acc = 2026
for i in range(len(lines)):
	lines[i] = lines[i][6:]
	acc = eval(lines[i]+'else acc' if 'if' in lines[i] else lines [i])

print('Part 1 =', acc)

cur = [2026, 2027]


for l in list(open('input11.txt'))[::-1]:

	x, _, y, *cond = l.split()[2:]

	if x == 'acc': pre = [b - int(y) for b in cur]
	if y == 'acc': pre = [int(x)-b+1 for b in cur[::-1]]

	if not cond: cur = pre; continue

	cmp, z = cond[2:]

	cut = int(z) + (cmp == '>')
	L,R = (cur, pre) if cmp == '>' else (pre, cur)

	L = [b for b in L if b < cut]
	R = [b for b in R if b > cut]

	cur = L + ([cut] if len(L+R) %2 else []) + R


print('Part 2:',sum(cur[1::2]) - sum(cur[::2]))
#Credit: google, had to use it to find out what eval was and how to utilize it.
#Yes there is a giant amount of syntax warnings, yes the answers are still going to be correct, just ignore them.
