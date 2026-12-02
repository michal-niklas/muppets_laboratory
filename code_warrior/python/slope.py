def getSlope(p1, p2):
	''' Return the slope of the line through p1 and p2
	'''
	if p1[0] == p2[0]:
		return None
	m = (p2[1] - p1[1]) / (p2[0] - p1[0])
	return m


import codewars_test as test


test.describe("getSlope(p1, p2)")
test.it("Should calculate the existing non-zero between 2 points")
test.assert_equals(getSlope([1,1],[2,2]), 1, "Incorrect Slope")
test.assert_equals(getSlope([11,1],[1,11]), -1, "Incorrect Slope")
# okay
test.it("Should return None if the line passing through the points is vertical")
test.assert_equals(getSlope([1,1],[1,2]), None, "Incorrect Slope")
# okay
test.it("Should return None if the same point is given twice")
test.assert_equals(getSlope([1,1],[1,1]), None, "Incorrect Slope")
