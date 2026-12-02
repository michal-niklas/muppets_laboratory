import Test as test

def find_the_ball(start, swaps):
	if not swaps:
		return start
	ball = start
	for x, y in swaps:
		if x == ball:
			ball = y
		elif y == ball:
			ball = x
	return ball


test.it("An empty swap does nothing")
test.assert_equals(find_the_ball(5,[]), 5)

test.it("Finding the ball with sequences")
test.assert_equals(find_the_ball(0, [(0, 1), (1, 2), (1, 0)]), 2)
test.assert_equals(find_the_ball(0, [(0, 1), (2, 1), (0, 1)]), 2)
