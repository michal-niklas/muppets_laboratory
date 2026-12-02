import Test as test

from codecs import encode as _dont_use_this_


LETTERS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'


def rot13(message):
	result = []
	for c in message:
		c2 = c
		c2_idx = LETTERS.find(c2)
		if c2_idx < 0:
			result.append(c)
		else:
			c2_idx += 13
			if c2_idx >= 2 * 26:
				c2_idx -= 26
			elif c2_idx >= 26 and c2_idx < 26 + 13:
				c2_idx -= 26
			result.append(LETTERS[c2_idx])
	return ''.join(result)


def main():
	test.assert_equals(rot13("atestz"), "ngrfgm")
	test.assert_equals(rot13("Test"), "Grfg")
	test.assert_equals(rot13("TEST"), "GRFG")
	test.assert_equals(rot13("ATESTZ"), "NGRFGM")
	test.assert_equals(rot13("Codewars"), "Pbqrjnef")
	test.assert_equals(rot13("CodeWars"), "PbqrJnef")
	test.assert_equals(rot13("Pbqrjnef"), "Codewars")
	test.assert_equals(rot13("PbqrJnef"), "CodeWars")
	for c in LETTERS:
		c2 = rot13(c)
		test.assert_equals(rot13(c2), c)

main()
