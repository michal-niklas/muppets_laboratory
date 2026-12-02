import Test as test


def gcd(a, b):
	# gcd - greatest common divisor
	# Euklides
	if b == 0:
		return a
	return gcd(b, a % b)


def lcm(args):
	# najmniejsza wspolna wielokrotnosc
	# lcm - least common multiple
	if not args:
		return None
	if len(args) == 1:
		return args[0]
	if len(args) == 2:
		return args[0] * args[1] / gcd(args[0], args[1])
	a = args[0]
	b = lcm(args[1:])
	return lcm([a, b])


def convertFracts(lst):
	d = lcm([a[1] for a in lst])
	return [[a[0] * d / a[1], d] for a in lst]


def test_unit():
	
	a = [[1, 2], [1, 3], [1, 4]]
	b = [[6, 12], [4, 12], [3, 12]]
	test.assert_equals(convertFracts(a), b)


test_unit()
