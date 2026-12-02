#!/usr/bin/env python
# -*- coding: utf8 -*-

# weird binary

import Test


def from_binary_str(number):
	s = number
	r = 0
	if s and s != '0':
		base = -2
		for n, d in enumerate(s[::-1]):
			r += int(d) * (base ** n)
	return 'From binary: %s is %s' % (number, r)


def from_decimal(number):
	i = number
	if not i:
		r = '0'
	else:
		base = -2
		digits = []
		while i != 0:
			i, remainder = divmod(i, base)
			if remainder < 0:
				i += 1
				remainder -= base
			digits.append(str(remainder))
		r = ''.join(digits[::-1])
	return 'From decimal: %s is %s' % (number, r)


def skrzat(base, number):
	if base.startswith('b'):
		return from_binary_str(number)
	return from_decimal(number)


def main():
	Test.assert_equals(skrzat('b', '1001101'), 'From binary: 1001101 is 61')
	Test.assert_equals(skrzat('b', '0111111'), 'From binary: 0111111 is -21')
	Test.assert_equals(skrzat('d', -137), 'From decimal: -137 is 10001011')
	Test.assert_equals(skrzat('d', 137), 'From decimal: 137 is 110011001')


if __name__ == '__main__':
	main()
