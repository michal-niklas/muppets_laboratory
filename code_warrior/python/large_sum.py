import Test as test


def f1(n, m):
	print('n=%s    m=%s' % (n, m))
	result = 0L
	i = 0
	while i < n:
		i += 1
		result += i % m
	return result


"""
f(78412512, 74409085)
2925315311903382.0 should equal 2776369643937948.0

f(69218438, 98648538)
5809744935251744.0 should equal 2395596114189141.0

"""

def f(n, m):
	"""for i from 1 to n, do i % m and return the sum"""
	def sum_first_integers(l):
		l = long(l)
		return l * (l + 1) / 2
	#print('n=%s    m=%s' % (n, m))
	part = sum_first_integers(m - 1)
	rest = sum_first_integers(n % m)
	return part * (n / m) + rest


f = f

#for i in range(1, 20):
#	print('%d: sum %d' % (i, sum_first_integers(i)))


if 1:
	test.describe('')
	test.it('f(10, 5)')
	test.assert_equals(f(10, 5), 20)
	test.it('f(11, 5)')
	test.assert_equals(f(11, 5), 21)
	test.it('f(12, 5)')
	test.assert_equals(f(12, 5), 23)
	test.it('f(13, 5)')
	test.assert_equals(f(13, 5), 26)
	test.it('f(14, 5)')
	test.assert_equals(f(14, 5), 30)
	test.it('f(15, 5)')
	test.assert_equals(f(15, 5), 30)

	test.it('f(20, 20)')
	test.assert_equals(f(20, 20), 190)

	test.it('f(15, 10)')
	test.assert_equals(f(15, 10), 60)

	test.it('f(10, 50)')
	test.assert_equals(f(10, 50), 55)


if 1:
	test.it('f(24481397, 87828611)')
	test.assert_equals(f(24481397, 87828611), 299669411776503)

	test.it('f(78412512, 74409085)')
	test.assert_equals(f(78412512, 74409085), 2776369643937948)

	test.it('f(69218438, 98648538)')
	test.assert_equals(f(69218438, 98648538), 2395596114189141)
	#5809744935251744.0 should equal 2395596114189141.0

	test.it('f(49857292, 91134003)')
	test.assert_equals(f(49857292, 91134003), 1242874807715278)
	# 3514722082136570L should equal 1242874807715278.0
