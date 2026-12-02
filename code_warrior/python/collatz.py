import Test as test


def collatz(n):
	r = [n, ]
	while n > 1:
		if n % 2 == 0:
			n = int(n / 2)
		else:
			n = 3 * n + 1
		r.append(n)
	return '->'.join([str(x) for x in r])

test.assert_equals(collatz(3),"3->10->5->16->8->4->2->1")
