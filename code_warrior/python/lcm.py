import Test as test

import sys

def reduce_args(*args):
	result = []
	sr = []
	for n in args:
		sr.append(n)
	sr = sorted(set(sr))
	sys.stderr.write('before reduction: %s\n' % (sr))
	if len(sr) < 3:
		return sr
	for i in range(len(sr) - 2):
		i_ok = True
		for j in range(i + 1, len(sr)):
			if sr[j] % sr[i] == 0:
				#print('redukcja %d %d %s bo %s %% %s == 0' % (i, j, sr[i], sr[j], sr[i]))
				i_ok = False
				break
		if i_ok:
			result.append(sr[i])
	result.append(sr[-2])
	result.append(sr[-1])
	sys.stderr.write('after reduction: %s\n' % (result))
	return result


def lcm1(*args0):
	"""Compute the least common multiple of some non-negative integers"""
	sys.stderr.write('args:' + str(args0) + '\n')
	result = 1
	if len(args0) == 0:
		return 1
	if len(args0) == 1:
		return args0[0]
	for n in args0:
		if n == 0:
			return 0
	args = reduce_args(*args0)
	for arg in args:
		result *= arg
	m = max(args)
	r = result - m
	while r > 0:
		ok = 1
		for arg in args:
			if r % arg != 0:
				ok = 0
				break
		if ok:
			result = r
		r -= m
	return result


def nwd(a, b):
	# Euklides
	if a == b:
		return a
	while a != b:
		while a > b:
			a -= b
		while b > a:
			b -= a
	return a


def nww(args):
	if not args:
		return None
	if len(args) == 1:
		return args[0]
	if len(args) == 2:
		return args[0] * args[1] / nwd(args[0], args[1])
	a = args[0]
	b = nww(args[1:])
	return nww([a, b])


def lcm(*args):
	#sys.stderr.write('args:' + str(args) + '\n')
	for a in args:
		if a == 0:
			return 0
	return nww(list(args))


def main():
	test.assert_equals(lcm(0), 0)
	test.assert_equals(lcm(9), 9)
	test.assert_equals(lcm(0, 1), 0)
	test.assert_equals(lcm(2, 5), 10)
	test.assert_equals(lcm(2, 3, 4), 12)
	test.assert_equals(lcm(2, 3, 6, 4, 8, 12), 24)
	test.assert_equals(lcm(10, 5, 75, 15, 25, 30), 150)
	test.assert_equals(lcm(10, 5, 75, 15, 25, 30), 150)
	test.assert_equals(lcm(4, 5, 6, 7, 9, 10, 15, 17, 18), 21420)


	test.assert_equals(lcm(2, 5), 10)
	test.assert_equals(lcm(2, 3, 4), 12)
	test.assert_equals(lcm(9,), 9)
	test.assert_equals(lcm(0,), 0)
	test.assert_equals(lcm(0, 1, 0), 0)
	test.assert_equals(lcm(1, 1, 1), 1)
	test.assert_equals(lcm(5, 6, 7, 9, 6, 9, 18, 4, 5, 15, 15, 10, 17, 7), 21420)
	test.assert_equals(lcm(17, 20, 4, 15, 4, 18, 12, 14, 20, 19, 2, 14, 13, 7), 21420)
	test.assert_equals(lcm(11, 13, 4, 5, 17, 4, 10, 13, 16, 13, 13), 21420)
	test.assert_equals(lcm(20, 1, 6, 10, 3, 7, 8, 4), 21420)
	test.assert_equals(lcm(3, 9, 9, 19, 18, 14, 18, 9), 21420)
	test.assert_equals(lcm(3, 9, 9, 19, 18, 14, 18, 0), 21420)
	test.assert_equals(lcm(19, 3, 20, 15, 4, 17, 14), 21420)
	test.assert_equals(lcm(), 1)
	test.assert_equals(lcm(14, 13, 9, 16, 11, 7, 1, 5, 16, 9, 0, 0, 11, 14, 0, 6, 15, 5, 5, 13, 17, 2), 21420)
	test.assert_equals(lcm(17, 3, 0, 16, 11, 12, 12, 4, 3, 17, 17, 5, 15, 10, 1, 0, 13), 21420)
	test.assert_equals(lcm(6, 4, 13, 15, 7), 21420)
	test.assert_equals(lcm(1,), 1)
	test.assert_equals(lcm(17, 15, 4, 4, 5, 0), 21420)
	test.assert_equals(lcm(14, 6, 9, 2, 14, 16, 7, 12, 5, 9, 13, 0, 16, 5, 8, 11, 8, 7, 6, 3, 7, 6, 14, 10), 21420)
	test.assert_equals(lcm(2, 0, 7, 12, 8, 8, 7, 2, 4, 14, 4, 16, 6, 4, 16, 5, 15, 1, 8, 4, 17, 16), 21420)
	test.assert_equals(lcm(7,), 7)
	test.assert_equals(lcm(7, 6, 14, 0, 6, 15, 5, 10, 14, 5, 17, 3, 1, 4, 3, 2, 2), 21420)
	test.assert_equals(lcm(1, 8, 13, 14, 5, 8, 9, 4, 2, 7, 4, 1, 6, 1), 21420)
	test.assert_equals(lcm(12, 16, 16, 2, 16, 17, 9, 12, 4, 16, 16, 0, 0, 5, 7, 11, 11, 7, 7, 17, 3, 0, 7, 3, 16), 21420)
	test.assert_equals(lcm(7,), 7)
	test.assert_equals(lcm(14, 5, 5, 17, 14, 2, 7, 2, 5, 12, 4, 10, 6, 9, 1, 11, 5), 21420)
	test.assert_equals(lcm(1, 6, 15, 6, 7, 0, 12, 12, 0, 5, 12, 1, 13, 12, 8, 3, 0, 14, 2), 21420)
	test.assert_equals(lcm(17, 14, 15, 7, 16, 7, 0, 14, 8, 7, 11, 16, 15, 12, 4), 21420)
	test.assert_equals(lcm(15, 10, 10, 8, 4, 6, 4, 11, 16, 1, 9, 7), 21420)
	test.assert_equals(lcm(3, 5, 17, 3, 5, 16, 13, 6, 1), 21420)
	test.assert_equals(lcm(14, 7, 10, 3, 0, 5, 16, 9, 10, 5, 6, 16, 13), 21420)
	test.assert_equals(lcm(5, 8, 3, 12, 13, 11, 6, 5, 7, 2, 9, 10, 14, 5, 11, 12, 16, 10, 4, 10, 3, 17, 7), 21420)
	test.assert_equals(lcm(13, 13, 5, 13, 7, 3, 12, 7, 6, 13, 11, 7, 1, 6, 2, 11, 16, 6, 6, 14, 13, 17, 7, 10, 12), 21420)
	test.assert_equals(lcm(12, 14, 15, 15, 13, 3, 5, 17), 21420)
	test.assert_equals(lcm(7, 2, 7, 1, 16, 15, 17, 12, 12, 17, 5, 2, 16, 12, 1, 7, 16, 17, 4, 9, 13, 6, 4, 15, 14), 21420)
	test.assert_equals(lcm(11, 12, 12), 21420)
	test.assert_equals(lcm(13, 2, 10, 3, 5, 15, 13, 14, 10, 15, 7, 2, 16, 15, 11, 8, 2, 16, 0, 14, 7, 3, 3), 21420)
	test.assert_equals(lcm(6, 6, 5, 2, 11, 10, 17, 14, 14, 8, 9, 6, 7, 14, 6, 10, 13, 17, 0), 21420)
	test.assert_equals(lcm(8, 13, 7, 2, 9, 12, 5, 5, 9, 14, 2), 21420)
	test.assert_equals(lcm(8, 6, 6, 13, 12), 21420)
	test.assert_equals(lcm(17, 12, 4, 11, 10, 3, 2, 3, 0, 4, 9, 15, 17, 17, 16, 9), 21420)
	test.assert_equals(lcm(13, 11, 9, 13, 12, 0, 8, 7, 11, 12, 3, 0, 15, 14, 15, 13, 4, 1), 0)
	test.assert_equals(lcm(13,), 21420)
	test.assert_equals(lcm(11, 6, 12, 6, 8, 10, 4, 14), 21420)
	test.assert_equals(lcm(7, 16, 17, 4, 6, 10, 11, 4, 17, 0, 13, 10), 21420)
	test.assert_equals(lcm(15, 12, 14, 2, 16, 5, 11, 12, 4, 16, 14, 17, 15, 16, 3, 4, 2, 12, 10), 21420)
	test.assert_equals(lcm(16, 9, 9, 10), 21420)
	test.assert_equals(lcm(5, 9, 2), 21420)
	test.assert_equals(lcm(0, 4, 3, 5, 10, 11, 2, 8, 7, 9, 2, 0, 2, 6, 6, 9), 21420)
	test.assert_equals(lcm(15, 4, 17, 4, 5, 6, 8, 0, 3, 6, 14, 6, 13, 15, 12, 11, 15, 4, 7, 13, 2, 6, 13, 11, 3), 21420)
	test.assert_equals(lcm(9, 1, 15, 9, 2, 16, 0, 5, 13), 0)
	test.assert_equals(lcm(15, 4, 12, 4, 1, 12, 1, 6, 13, 6, 15, 12, 11, 4, 5, 12, 11, 9, 5, 5, 11, 13, 16), 21420)
	test.assert_equals(lcm(8, 10, 17, 8, 10, 14, 7, 9, 14, 11, 8, 14, 4, 12, 4, 10, 3, 9, 17, 13, 15, 11), 21420)
	test.assert_equals(lcm(5, 16, 16, 14, 5, 6, 7, 9, 12, 10, 12, 10, 2, 7, 17, 2, 14, 15, 8), 21420)
	test.assert_equals(lcm(17, 15, 16, 14, 2, 5, 4, 10, 8, 1, 8), 21420)
	test.assert_equals(lcm(11, 3, 1, 16, 3, 12, 12, 10, 13, 13, 14, 17, 7, 17, 13, 7, 16), 21420)
	test.assert_equals(lcm(5, 11, 9, 6, 13, 15, 4, 10, 14), 21420)
	test.assert_equals(lcm(7, 4, 9, 11, 7, 6, 13, 13, 12, 3, 16, 2, 2, 10, 0, 13, 3, 16), 21420)
	test.assert_equals(lcm(3, 0, 4, 3, 11, 5, 8, 4, 9, 10, 16, 13, 0, 12, 4, 14, 11, 4, 6, 9, 0, 17, 11, 12), 21420)
	test.assert_equals(lcm(1, 10, 8, 13, 12, 1, 15, 7, 8, 15, 12, 4, 14, 4, 4, 17, 1, 7, 8, 2, 0, 0, 16, 5), 21420)
	test.assert_equals(lcm(1, 17, 0, 13, 12, 15, 0, 16, 9, 3, 11, 16, 12, 17, 13, 11, 6, 2, 10, 7, 9, 1, 5, 7), 21420)
	test.assert_equals(lcm(3, 5, 11, 14, 12, 17, 8, 9, 17, 17, 11, 9, 0, 6, 5, 0, 5, 6, 15), 21420)
	test.assert_equals(lcm(5, 0, 12, 8, 10, 6, 5, 6, 12, 5, 17, 13, 1, 6, 6, 7, 15, 10), 21420)
	test.assert_equals(lcm(10, 17, 0), 21420)
	test.assert_equals(lcm(15, 17, 17, 4, 17, 4), 21420)
	test.assert_equals(lcm(3, 2, 6), 21420)
	test.assert_equals(lcm(14, 0, 9), 21420)
	test.assert_equals(lcm(17, 10, 4, 12, 0, 2, 12, 9, 14, 5, 15, 5, 12, 5, 7), 21420)
	test.assert_equals(lcm(13, 5, 17, 17, 11, 17, 11, 11), 21420)
	test.assert_equals(lcm(2, 12, 15, 15, 2, 8, 8, 11, 1, 4, 12, 4), 21420)
	test.assert_equals(lcm(4, 5, 12, 12, 17, 5, 2, 3, 10, 9, 5, 4, 8), 21420)
	test.assert_equals(lcm(2, 6, 11, 8, 12), 21420)
	test.assert_equals(lcm(10, 10, 1, 6, 10, 2, 16, 10, 7, 6, 16, 8, 10, 13, 7, 16, 16, 14, 3, 13, 5, 9, 17, 14), 21420)
	test.assert_equals(lcm(12, 4, 8, 16, 6, 14, 1, 6, 9, 9, 11, 14, 12, 9, 12, 3), 21420)
	test.assert_equals(lcm(4, 10, 3, 9, 13, 2, 1, 16, 10, 4, 15, 3, 11, 7, 5, 1, 3, 14, 4, 15, 8), 21420)
	test.assert_equals(lcm(9, 5, 6, 11, 6, 8, 16, 3, 1, 15, 9, 11, 7), 21420)
	test.assert_equals(lcm(12, 4, 11, 6, 17, 5, 3, 17), 21420)
	test.assert_equals(lcm(5, 3, 6, 14, 11, 11, 6, 11, 8, 6, 8, 16, 7, 3, 17), 21420)
	test.assert_equals(lcm(3, 12, 11, 15, 17, 14, 5, 2, 11, 1, 5, 13, 17, 2, 6, 11, 6, 2, 12, 12, 17), 21420)
	test.assert_equals(lcm(14, 11, 6, 11, 14, 6, 14, 4, 4, 9, 5, 12), 21420)
	test.assert_equals(lcm(4, 4, 3, 0, 2, 5, 14, 9, 2, 17, 16, 2, 13, 14, 14, 7, 9, 3, 8, 12), 21420)
	test.assert_equals(lcm(4, 6, 1, 12, 0, 3, 11, 16, 10, 14, 17, 16, 12, 10, 16, 5, 11, 7, 1), 21420)
	test.assert_equals(lcm(9, 10, 12, 6, 13, 5, 6, 15, 6, 8, 11, 16, 16, 4, 9, 2, 11, 8, 1, 12), 21420)
	test.assert_equals(lcm(1, 1, 6, 1, 5, 10, 13, 5, 17, 15, 14, 14, 8, 4, 7), 21420)
	test.assert_equals(lcm(6, 16, 2, 11, 5, 1), 21420)
	test.assert_equals(lcm(5, 4, 10, 3, 13), 21420)
	test.assert_equals(lcm(1, 5, 17, 9), 21420)
	test.assert_equals(lcm(12, 10, 12, 3, 2, 4, 7, 14, 4, 14, 17, 8, 8, 17, 17, 13, 6, 9, 15), 21420)
	test.assert_equals(lcm(15, 14, 9, 13, 0), 21420)
	test.assert_equals(lcm(4, 15, 14, 13, 1, 1, 5, 15, 4, 10, 9, 10, 17, 11, 13, 17), 21420)
	test.assert_equals(lcm(6, 14, 7, 4, 0, 17, 1, 0, 12, 8, 0, 9, 12, 1, 12, 7, 11, 12, 14, 6, 9, 12, 2, 17, 5), 21420)
	test.assert_equals(lcm(9, 5, 13, 14, 4, 4, 6), 21420)
	test.assert_equals(lcm(8, 9, 12, 10, 14, 10, 10, 12, 5, 10, 17, 12), 21420)
	test.assert_equals(lcm(4, 11, 9, 9, 6, 0, 2, 6, 16, 8, 14, 0, 8, 1, 16, 0, 2, 3, 13, 2, 0, 10, 3), 21420)
	test.assert_equals(lcm(11,), 21420)
	test.assert_equals(lcm(9, 3, 15, 7, 1, 15, 13, 11, 5, 7, 3, 7), 21420)
	test.assert_equals(lcm(15, 16, 11, 2, 3, 6, 10, 16, 0, 10, 13, 10), 21420)
	test.assert_equals(lcm(15, 14, 2, 11, 3, 9, 3, 7, 14, 16, 8, 6, 4, 10, 15), 21420)
	test.assert_equals(lcm(13, 17, 0, 6, 9, 16, 15, 5, 10, 16, 3, 15, 4, 13, 16, 16, 8, 6, 16, 1), 21420)
	test.assert_equals(lcm(11, 1, 8, 0, 9, 3, 5, 3, 17, 5, 8, 16, 0, 11, 0), 21420)
	test.assert_equals(lcm(5, 1, 4, 16, 15), 21420)
	test.assert_equals(lcm(11, 2, 6, 3, 13, 13, 6, 9, 15), 21420)
	test.assert_equals(lcm(17, 11, 1, 12, 4, 9, 7, 13, 16, 6, 13), 2450448)
	test.assert_equals(lcm(13, 14, 17, 12), 18564)
	test.assert_equals(lcm(1, 6, 12, 6, 16, 13, 3, 5, 17, 13, 10, 4, 4, 7, 9, 1, 14, 6, 14, 17, 7, 5, 10, 4, 9), 1113840)
	test.assert_equals(lcm(0, 14, 3, 12, 15), 0)
	test.assert_equals(lcm(11, 8, 17), 1496)
	test.assert_equals(lcm(14, 8, 10), 280)
	test.assert_equals(lcm(13, 6, 5, 0, 16, 11, 11, 1, 7, 12), 0)
	test.assert_equals(lcm(13, 1, 6, 15, 14, 2, 2, 17, 5, 8), 185640)
	test.assert_equals(lcm(6, 16), 48)
	test.assert_equals(lcm(2, 7, 4, 6, 13, 4, 4, 14, 5, 5, 16, 7, 4, 1), 21840)
	test.assert_equals(lcm(14, 2, 14, 10, 17, 8, 6, 15), 14280)


main()
