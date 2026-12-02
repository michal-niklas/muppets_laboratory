import Test as test

import string

POSITIONS = {}


def alphabet_position(text):
	if not POSITIONS:
		for idx, c in enumerate(string.ascii_lowercase):
			POSITIONS[c] = str(idx + 1)
	txt = [c for c in text.lower() if c in string.ascii_lowercase]
	return ' '.join([POSITIONS[c] for c in txt])


def test_unit():
	from random import randint
	test.assert_equals(alphabet_position("The sunset sets at twelve o' clock."), "20 8 5 19 21 14 19 5 20 19 5 20 19 1 20 20 23 5 12 22 5 15 3 12 15 3 11")
	test.assert_equals(alphabet_position("The narwhal bacons at midnight."), "20 8 5 14 1 18 23 8 1 12 2 1 3 15 14 19 1 20 13 9 4 14 9 7 8 20")

	number_test = ""
	for item in range(10):
		number_test += str(randint(1, 9))
	test.assert_equals(alphabet_position(number_test), "")

test_unit()
