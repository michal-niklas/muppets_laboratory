import Test as test

DESCENDIG_ROMAN = {'CM': 900, 'CD': 400, 'XC': 90, 'XL': 40, 'IX': 9, 'IV': 4}

ROMAN_DIGITS = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}


def to_roman(n):
	def add_digits(c, digits):
		"""digits: IVX"""
		if c < 3:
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


def solution(n):
	return to_roman(n)


test.assert_equals(solution(1), 'I', "solution(1),'I'")
test.assert_equals(solution(4), 'IV', "solution(4),'IV'")
test.assert_equals(solution(6), 'VI', "solution(6),'VI'")
