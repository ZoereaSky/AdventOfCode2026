C  = lambda s: complex(*eval(s))


def parse(line):
	match line.split():
		case a,_,_,c:     return {0: C(c), a: 1}              # at
		case a,_,c,_,b:   return {0: C(c), a: 1, b:-1}        # from
		case a,_,_,b,_,c: return {0: 0,    a: 2, b:-1, c:-1}  # between

eqs = [parse(line) for line in open('input7.txt')]

for e in eqs:
	p = next(r for r in e if r and e[r])
	c = e[p]
	for x in e: e[x] /= c
	for f in eqs:
		if f != e and p in f:
			c = f[p]
			for x in e:
				if x not in f: f[x] = 0
				f[x] -= e[x] * c

for x in 'SHOVEL', 'X':
	print(next(e[0] for e in eqs if e.get(x)))

	#credit: a lot of google and reddit. most of the math was easy but used a lot of reddit ones from last year to
	#format it

