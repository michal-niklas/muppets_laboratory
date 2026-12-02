import Test


def luck_check(s):
	try:
		_ = int(s)
		d = len(s) / 2
		return sum([int(x) for x in s[:d]]) == sum([int(x) for x in s[-d:]])
	except:
		raise ValueError('not a valid number')


Test.assert_equals(luck_check('683179'), True, "The function doesn't recognise a lucky ticket number")
Test.assert_equals(luck_check('683000'), False, 'The function doesn\'t return true for a wrong number')
Test.it("should raise an error for string with illegal characters")

for s in ('6F43E8', None, 123, 'ala', ''):
	Test.expect_error("It should give an error for invalid input", lambda: luck_check(s))
