import Test

DIGITS_1 = {0: 'zero',
	1: 'one',
	2: 'two',
	3: 'three',
	4: 'four',
	5: 'five',
	6: 'six',
	7: 'seven',
	8: 'eight',
	9: 'nine',
	10: 'ten',
	11: 'eleven',
	12: 'twelve',
	13: 'thirteen',
	14: 'fourteen',
	15: 'fifteen',
	16: 'sixteen',
	17: 'seventeen',
	18: 'eighteen',
	19: 'nineteen',
	}


DIGITS_2 = {20: 'twenty',
	30: 'thirty',
	40: 'forty',
	50: 'fifty',
	60: 'sixty',
	70: 'seventy',
	80: 'eighty',
	90: 'ninety',
	100: 'one hundred',
	}

def small_int_to_english(n):
	if n < 0:
		return None
	if n < 20:
		return DIGITS_1[n]
	if n < 100:
		d, r = divmod(n, 10)
		return '%s %s' % (DIGITS_2[d * 10], DIGITS_1[r])
	return None

def int_to_english(n):
	"""integer range 10**26, names: https://www.codewars.com/kata/53c94a82689f84c2dd00007d/train/python"""
	if n < 100:
		return small_int_to_english(n)
	sn = str(n)
	while len(sn) % 3 != 0:
		sn = '0' + sn
	groups =

Test.expect(int_to_english(15) == 'fifteen', "'fifteen' expected")
Test.expect(int_to_english(47) == 'forty seven' or int_to_english(47) == 'forty-seven', "'forty seven' or 'forty-seven' expected")
Test.expect(int_to_english(536) == 'five hundred thirty six' or int_to_english(536) == 'five hundred and thirty-six', "'five hundred thirty six' or 'five hundred and thirty-six' expected")
Test.expect(int_to_english(12356) == 'twelve thousand three hundred fifty six' or int_to_english(12356) == 'twelve thousand three hundred and fifty-six', "'twelve thousand three hundred fifty six' or 'twelve thousand three hundred and fifty-six' expected")

Test.assert_equals(int_to_english(15), 'fifteen')
Test.assert_equals(int_to_english(47), 'forty seven')
Test.assert_equals(int_to_english(536), 'five hundred thirty six')
Test.assert_equals(int_to_english(12356), 'twelve thousand three hundred fifty six')
