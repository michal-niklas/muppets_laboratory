import Test

DESCENDIG_ROMAN = {'CM': 900, 'CD': 400, 'XC': 90, 'XL': 40, 'IX': 9, 'IV': 4}

ROMAN_DIGITS = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}


def solution(roman0):
	"""complete the solution by transforming the roman numeral into an integer"""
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

Test.assert_equals(solution('MCMXC'), 1990)
Test.assert_equals(solution('MMVIII'), 2008)
Test.assert_equals(solution('MDCLXVI'), 1666)
Test.assert_equals(solution('XXI'), 21)
Test.assert_equals(solution('XXIX'), 29)
