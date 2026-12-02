import Test


class Converter():
	@staticmethod
	def to_ascii(h):
		h = h.lower()
		result = []
		i = 0
		while i < len(h):
			hex_chr = h[i:i + 2]
			result.append(chr(int(hex_chr, 16)))
			i += 2
		return ''.join(result)

	@staticmethod
	def to_hex(s):
		result = []
		for c in s:
			result.append('%02x' % (ord(c)))
		return ''.join(result)


s = "Look mom, no hands"
h = "4c6f6f6b206d6f6d2c206e6f2068616e6473"

Test.assert_equals(Converter.to_hex(s), h)
Test.assert_equals(Converter.to_ascii(h), s)
Test.assert_equals(Converter.to_hex(Converter.to_ascii(h)), h)
Test.assert_equals(Converter.to_ascii(Converter.to_hex(s)), s)
