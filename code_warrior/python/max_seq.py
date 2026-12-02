import Test as test


def maxSequence(arr):
	r = 0
	if not arr:
		return 0
	for i in range(len(arr)):
		for j in range(i + 1, len(arr) + 1):
			s = sum(arr[i:j])
			if s > r:
				r = s
	return r


test.describe("Tests")
test.it('should work on an empty array')   
test.assert_equals(maxSequence([]), 0)
test.it('should work on the example')
test.assert_equals(maxSequence([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)

