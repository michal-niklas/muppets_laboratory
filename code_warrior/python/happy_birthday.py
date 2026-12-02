def wrap(height, width, length):
	a = sorted([height, width, length])
	return 20 + 4 * a[0] + 2 * a[1] + 2 * a[2]

import codewars_test as test

@test.describe("wrap present")
def tests():
    @test.it("basic tests")
    def basic():
        test.assert_equals(wrap(17, 32, 11), 162)
        test.assert_equals(wrap(13, 13, 13), 124)
        test.assert_equals(wrap(1, 3, 1), 32)    
