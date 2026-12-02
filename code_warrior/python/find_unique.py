import codewars_test as test

def find_uniq(arr):
	x = arr[0]
	y = arr[1]
	z = arr[2]
	if x == y and y == z:
		for n in arr:
			if n != x:
				return n
	else:
		if x == y:
			return z
		if x == z:
			return y
	return x


@test.describe("Basic Tests")
def f():
    @test.it("Simple tests")
    def _():
        test.assert_equals(find_uniq([ 1, 1, 1, 2, 1, 1 ]), 2)
        test.assert_equals(find_uniq([ 0, 0, 0.55, 0, 0 ]), 0.55)
        test.assert_equals(find_uniq([ 3, 10, 3, 3, 3 ]), 10)
