class VigenereCipher(object):
	def __init__(self, key, alphabet):
		self.key = key
		self.alphabet = alphabet

	def encode_letter(self, ch, i):
		try:
			o1 = self.alphabet.index(ch)
			i = i % len(self.key)
			o2 = self.alphabet.index(self.key[i])
			return self.alphabet[(o1 + o2) % len(self.alphabet)]
		except ValueError:
			return ch

	def decode_letter(self, ch, i):
		try:
			o1 = self.alphabet.index(ch)
			p2 = i % len(self.key)
			o2 = self.alphabet.index(self.key[p2])
			idx2 = o1 - o2
			#if idx2 < 0:
			#	idx2 += len(self.alphabet)
			return self.alphabet[idx2]
		except ValueError:
			return ch

	def encode(self, text):
		result = []
		for i, c in enumerate(text):
			result.append(self.encode_letter(c, i))
		return ''.join(result)

	def decode(self, text):
		result = []
		for i, c in enumerate(text):
			result.append(self.decode_letter(c, i))
		return ''.join(result)


import codewars_test as test


def test_unit():
	abc = "abcdefghijklmnopqrstuvwxyz"
	key = "password"
	c = VigenereCipher(key, abc)

	test.assert_equals(c.encode('codewars'), 'rovwsoiv')
	test.assert_equals(c.decode('rovwsoiv'), 'codewars')

	test.assert_equals(c.encode('waffles'), 'laxxhsj')
	test.assert_equals(c.decode('laxxhsj'), 'waffles')

	test.assert_equals(c.encode('CODEWARS'), 'CODEWARS')
	test.assert_equals(c.decode('CODEWARS'), 'CODEWARS')


test_unit()
