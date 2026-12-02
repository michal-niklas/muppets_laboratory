import Test as test

def convert(degrees):
	result = [int(degrees),]
	rest = degrees - int(degrees)
	minutes = 60 * rest
	rest = minutes - int(minutes)
	seconds = 60 * rest
	if round(seconds) > 0:
		result.append(int(minutes))
		result.append(round(seconds))
	elif round(minutes) > 0:
		result.append(round(minutes))
	return result

test.assert_equals(convert(0),[0], "0 degrees");
test.assert_equals(convert(40.567), [40, 34, 1], "40 degrees, 34 minutes, 1 second");
test.assert_equals(convert(80.5),[ 80, 30 ], "70 degrees, 14 minutes, 2 seconds");
test.assert_equals(len(convert(70.234)), 3, "Length of the array should be 3");
test.assert_equals(convert(20.999), [20, 59, 56], "20 degrees, 59 minutes, 56 second");
test.assert_equals(convert(33.333)[1], 19, "Should return 19 minutes");
test.assert_equals(convert(50),[50], "50 degrees");
test.assert_equals(convert(0.0001398888888888889),[ 0, 0, 1 ], "0 degrees, 0 minutes, 1 second");
test.assert_equals(convert(0.0001388888888888888),[ 0 ], "0 degrees, 0 minutes, 0 second");
