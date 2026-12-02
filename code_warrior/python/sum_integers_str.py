import Test as test


def sum_integers(n):
	result = 0
	while n > 0:
		result += n
		n -= 1
	return result


def show_sequence(n):
	if n < 0:
		return "%d<0" % (n)
	if n == 0:
		return "0=0"
	r = '+'.join([str(x) for x in range(n + 1)])
	r += ' = %d' % (sum_integers(n))
	return r


test.describe("Example Tests")
tests = (
    (6, "0+1+2+3+4+5+6 = 21"),
    (7, "0+1+2+3+4+5+6+7 = 28"),
    (0, "0=0"),
    (-1, "-1<0"),
    (-10, "-10<0"),
)


for inp, exp in tests:
    test.assert_equals(show_sequence(inp), exp)
