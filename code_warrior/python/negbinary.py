import Test as test

# https://en.wikipedia.org/wiki/Negative_base


def int_to_negative_base(i, base):
	if not i:
		return '0'
	if base < 0:
		base *= -1
	digits = []
	while i != 0:
		i, remainder = divmod(i, -base)
		if remainder < 0:
			i += 1
			remainder += base
		digits.append(str(remainder))
	return ''.join(digits[::-1])


def int_to_negabinary(i):
	return int_to_negative_base(i, 2)


def negative_base_to_int(s, base):
	if not s or s == '0':
		return 0
	if base > 0:
		base *= -1
	result = 0
	for n, d in enumerate(s[::-1]):
		result += int(d) * (base ** n)
	return result


def negabinary_to_int(s):
	return negative_base_to_int(s, 2)


def main():
	test.assert_equals(int_to_negabinary(6), '11010')
	test.assert_equals(int_to_negabinary(-6), '1110')

	test.assert_equals(negabinary_to_int('11010'), 6)
	test.assert_equals(negabinary_to_int('1110'), -6)


if __name__ == '__main__':
	main()
