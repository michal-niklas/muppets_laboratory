import string


def shift_letter(c, n):
	r = string.ascii_lowercase.find(c)
	if r >= 0:
		idx = (r + n) % len(string.ascii_lowercase)
		return string.ascii_lowercase[idx]
	r = string.ascii_uppercase.find(c)
	if r >= 0:
		idx = (r + n) % len(string.ascii_uppercase)
		return string.ascii_uppercase[idx]
	return c


def pass_step1(s, n):
	"""shift each letter by a given number but the transformed letter must be a letter (circular shift),"""
	r = []
	for c in s:
		r.append(shift_letter(c, n))
	return ''.join(r)


def pass_step2(s):
	"""replace each digit by its complement to 9,"""
	r = []
	for c in s:
		if c in string.digits:
			r.append(str(9 - int(c)))
		else:
			r.append(c)
	return ''.join(r)


def pass_step3(s):
	"""keep such as non alphabetic and non digit characters,"""
	r = s
	return r


def pass_step4(s):
	"""downcase each letter in odd position, upcase each letter in even position (the first character is in position 0),"""
	r = []
	for i, c in enumerate(s):
		if i % 2 == 0:
			c = c.upper()
		else:
			c = c.lower()
		r.append(c)
	return ''.join(r)


def pass_step5(s):
	"""reverse the whole result."""
	return s[::-1]


def play_pass(s, n):
	r = s
	r = pass_step1(r, n)
	r = pass_step2(r)
	r = pass_step3(r)
	r = pass_step4(r)
	r = pass_step5(r)
	return r


import codewars_test as test


test.assert_equals(play_pass("I LOVE YOU!!!", 1), "!!!vPz fWpM J")

test.assert_equals(play_pass("MY GRANMA CAME FROM NY ON THE 23RD OF APRIL 2015", 2), "4897 NkTrC Hq fT67 GjV Pq aP OqTh gOcE CoPcTi aO")
