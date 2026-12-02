def digital_root(n):
	r = n
	while r >= 10:
		ns = str(r)
		r = 0
		for x in ns:
			r += int(x)
	return r


def test(n):
	print("%d: %d" % (n, digital_root(n)))


def main():
	for s in (0, 10, 11, 15, 111, 1111):
		test(s)


main()
