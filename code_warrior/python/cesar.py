LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encode_letter(c, shift):
	try:
		idx = LETTERS.index(c.upper())
		idx += shift
		if idx > 0:
			idx = idx % len(LETTERS)
		return LETTERS[idx]
	except:
		return c


class CaesarCipher(object):
	def __init__(self, shift):
		self.shift = shift

	def encode(self, st):
		return ''.join([encode_letter(c, self.shift) for c in st])

	def decode(self, st):
		return ''.join([encode_letter(c, -self.shift) for c in st])


import codewars_test as test


c = CaesarCipher(5)

test.assert_equals(c.encode('Codewars'), 'HTIJBFWX')
test.assert_equals(c.decode('HTIJBFWX'), 'CODEWARS')
