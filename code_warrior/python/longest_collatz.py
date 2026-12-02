import Test as test

COLLATZ_LENS = {0: 0, 1: 0}

def collatz_len(n0):
	n = n0
	if n in COLLATZ_LENS.keys():
		return COLLATZ_LENS[n]
	r = 0
	while n > 1:
		if n % 2 == 0:
			n = int(n / 2)
		else:
			n = 3 * n + 1
		r += 1
		if n in COLLATZ_LENS.keys():
			r += COLLATZ_LENS[n]
			break
	COLLATZ_LENS[n0] = r
	return r


def longest_collatz(input_array):
	ll = 0
	longest = input_array[0]
	for n in input_array:
		lc = collatz_len(n)
		if lc > ll:
			longest = n
			ll = lc
	return longest
    

#for i in range(10):
#	print('%d %d' % (i, collatz_len(i)))

test.describe("Basic tests")
test.assert_equals(longest_collatz([1, 5, 27, 4]), 27)
test.assert_equals(longest_collatz([64, 64, 27, 64]), 27)
test.assert_equals(longest_collatz([75, 226, 113, 340]), 75)
test.assert_equals(longest_collatz([340, 113, 226, 75]), 75)
test.assert_equals(longest_collatz([75, 113, 226, 75]), 75)

print(COLLATZ_LENS)
