import Test as test

def dig_pow(n, p):
	sn = str(n)
	i = 0
	r = 0
	for d in sn:
		r += int(d) ** (p + i)
		i += 1
	k, l = divmod(r, n)
	if l == 0:
		return k
	return -1

test.assert_equals(dig_pow(89, 1), 1)
test.assert_equals(dig_pow(92, 1), -1)
test.assert_equals(dig_pow(46288, 3), 51)
