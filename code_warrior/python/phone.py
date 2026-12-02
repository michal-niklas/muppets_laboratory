import Test

import re

RE_VALID_PHONE = re.compile(r'^\(\d{3}\) \d{3}-\d{4}$')


def validPhoneNumber(phoneNumber):
	"""(123) 456-7890 (don't forget the space after the close parentheses) """
	rx = RE_VALID_PHONE.search(phoneNumber)
	if rx:
		return True
	return False


Test.assert_equals(validPhoneNumber("(123) 456-7890"), True)
