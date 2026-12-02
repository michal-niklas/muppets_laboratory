import string


def weight(s):
	w = 0
	for c in s:
		if c in string.digits:
			w += int(c)
	return w, s


def order_weight(strng):
	arr = strng.split(' ')
	arr.sort(key=weight)
	return ' '.join(arr)


import codewars_test as test


@test.describe("Weight for weight")
def tests():
	@test.it("basic tests")
	def basics1():
		test.assert_equals(order_weight("103 123 4444 99 2000"), "2000 103 123 4444 99")
		test.assert_equals(order_weight("2000 10003 1234000 44444444 9999 11 11 22 123"), "11 11 2000 10003 22 123 1234000 44444444 9999")
		test.assert_equals(order_weight(""), "")
