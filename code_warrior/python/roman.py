import Test

DESCENDIG_ROMAN = {'CM': 900, 'CD': 400, 'XC': 90, 'XL': 40, 'IX': 9, 'IV': 4}

ROMAN_DIGITS = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}


class RomanNumerals:
	def __init__(self):
		pass

	@classmethod
	def to_roman(cls, n):
		def add_digits(c, digits):
			"""digits: IVX"""
			if c <= 3:
				return digits[0] * c
			if c == 4:
				return digits[:2]
			if c == 9:
				return digits[0] + digits[2]
			return digits[1] + (digits[0] * (c - 5))
		result = ''
		cnt, n = divmod(n, 1000)
		result += 'M' * cnt
		cnt, n = divmod(n, 100)
		result += add_digits(cnt, 'CDM')
		cnt, n = divmod(n, 10)
		result += add_digits(cnt, 'XLC')
		result += add_digits(n, 'IVX')
		return result

	@classmethod
	def from_roman(cls, roman0):
		result = 0
		roman = roman0
		for r, d in DESCENDIG_ROMAN.items():
			if r in roman:
				result += d
				roman = roman.replace(r, '')
		for r, d in ROMAN_DIGITS.items():
			result += (roman.count(r) * d)
			roman = roman.replace(r, '')
		if roman:
			raise ValueError('Strange roman numeral: [%s], remains: [%s]' % (roman0, roman))
		return result


#RomanNumerals = RomanNumeralsClass()


def test():
	if 1:
		for i in (1, 4, 5, 9, 10, 19, 20, 21, 49, 50, 51, 99, 100, 101, 499, 500, 501, 999, 1000, 1001):
			r = RomanNumerals.to_roman(i)
			i2 = RomanNumerals.from_roman(r)
			Test.assert_equals(i, i2, '%s = %s' % (i, r))
	Test.assert_equals(RomanNumerals.to_roman(1000), 'M')
	Test.assert_equals(RomanNumerals.to_roman(100), 'C')
	Test.assert_equals(RomanNumerals.to_roman(200), 'CC')
	Test.assert_equals(RomanNumerals.to_roman(400), 'CD')
	Test.assert_equals(RomanNumerals.to_roman(500), 'D')
	Test.assert_equals(RomanNumerals.to_roman(600), 'DC')
	Test.assert_equals(RomanNumerals.to_roman(1666), 'MDCLXVI')
	Test.assert_equals(RomanNumerals.from_roman('M'), 1000)
	Test.assert_equals(RomanNumerals.from_roman('MDCLXVI'), 1666)


test()
