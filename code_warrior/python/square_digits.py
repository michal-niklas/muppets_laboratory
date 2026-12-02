import test

def square_digits(num):
	r = []
	nums = str(num)
	for c in nums:
		cn = int(c)
		r.append(cn * cn)
	return int(''.join(str(s) for s in r))

test.assert_equals(square_digits(9119), 811181)
test.assert_equals(square_digits(0), 0)
