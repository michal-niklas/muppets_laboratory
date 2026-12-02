import Test as test


def sumDigits(number):
	if number < 0:
		number *= -1
	snumber = str(number)
	result = 0
	for sn in snumber:
		result += int(sn)
	return result

test.assert_equals(sumDigits(10), 1)
test.assert_equals(sumDigits(99), 18)
test.assert_equals(sumDigits(-32), 5)
