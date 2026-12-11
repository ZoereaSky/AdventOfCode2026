with open('input5.txt') as file:
		buttons = file.read().strip().split(' ')

f = []
args = []

def oct(x):
	p = 1
	out = 0
	while x:
		out += p * (x%8)
		x //= 8
		p *= 10
	return out
def rep(x, a, b):
	if a == 0 == x:
		return b
	out = 0
	p = 1
	while x:
		y = x % 10
		out += (p*b if y == a else p*y)
		x //= 10
		p *= 10
	return out

for i in range(len(buttons)):
	if buttons[i] == '[oct]':
		f.append(oct)
		args.append(())
	elif buttons[i] == '[bksp]' or '/' in buttons[i]:
		if buttons[i] == '[bksp]':
			val = 10
		else:
			val = int(buttons[i][2])
		f.append(lambda x,y: x//y)
		args.append((val,))
	elif '*' in buttons[i]:
		val = int(buttons[i][2])
		f.append(lambda x,y: x*y)
		args.append((val,))
	elif '->' in buttons[i]:
		val1 = int(buttons[i][1])
		val2 = int(buttons[i][4])
		f.append(rep)
		args.append((val1,val2))
	else:
		val = int(buttons[i][1])
		f.append(lambda x,y: x*10+y)
		args.append((val,))

def expand_all(to_do):
	new = set()
	for n in to_do:
		for i in range(len(buttons)):
			x = f[i](n, *args[i])
			if x < 10000:
				new.add(x)
	return new

nums = {0}
to_do = {0}
for _ in range(3):
	new = expand_all(to_do)
	to_do = new - nums
	nums |= new
print('Part1 =', sum(nums))

while to_do:
	new = expand_all(to_do)
	to_do = new - nums
	nums |= new
print('Part2 =', sum(nums))

#used a lot of google and math I already knew.

























