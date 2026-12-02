import Test as test


PADOVAN_CACHE = {0: 1, 1: 1, 2: 1}

def padovan(n):
	try:
		result = PADOVAN_CACHE[n]
	except KeyError:
		p1 = padovan(n - 3)
		p2 = padovan(n - 2)
		result = p1 + p2
		PADOVAN_CACHE[n] = result
	return result

test.describe("Example Tests")
tests = [
	# [input, expected],
	[0, 1],
	[1, 1],
	[2, 1],
	[3, 2],
	[4, 2],
	[5, 3],
	[6, 4],
	[7, 5],
	[8, 7],
	[9, 9]
]


for inp, exp in tests:
	test.assert_equals(padovan(inp), exp)
