import Test as test

def midpoint_sum(ints):
	if ints and len(ints) > 1:
		for i in range(1, len(ints) - 1):
			if sum(ints[:i]) == sum(ints[i + 1:]):
				return i
	return None


test.describe("Normal Cases")

test.expect(midpoint_sum([1,0,0]) is None, "[1,0,0] should equal None")
test.expect(midpoint_sum([0,0,1]) is None, "[0,0,1] should equal None")
test.expect(midpoint_sum([0,0]) is None, "[0,0] should equal None")

if 1:
	test.expect(midpoint_sum([4,1,7,9,3,9]) == 3, "[4,1,7,9,3,9] should return 3")
	test.expect(midpoint_sum([1,0,1]) == 1, "[1,0,1] should equal 1")
	test.expect(midpoint_sum([9,0,1,2,3,4]) == 2, "[9,0,1,2,3,4] should equal 2")
	test.expect(midpoint_sum([0,0,4,0]) == 2, "[0,0,4,0] should equal 2")
	test.expect(midpoint_sum([-10,3,7,8,-6,-13,21]) == 4, "[8,-6,-13,21] should equal 4")
	test.expect(midpoint_sum([1,1,1,1,-5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]) ==  52, "Large valid sequence: [1,1,1,1,-5,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1] should equal 52")
