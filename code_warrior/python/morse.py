#!/usr/bin/env python
# -*- coding: utf8 -*-


import Test

"""
Text content  H           E     L             L             O           [space] W             O               R           L             D
Morse Code    ····        ·     ·−··          ·−··          −−−                 ·−−           −−−             ·−·         ·−··          −··
Bit pattern   1010101 000 1 000 101110101 000 101110101 000 11101110111 0000000 101110111 000 11101110111 000 1011101 000 10111010 1000 1110101 00000000000000000
32-bit Value  -1,440,552,402                       | -1,547,992,901                    | -1,896,993,141                      | -1,461,059,584
Hex Value     AA22 EA2E                            | A3BB 80BB                         | 8EEE 2E8B                           | A8EA 0000
              ^        ^          ^        ^        ^         ^       ^         ^       ^         ^        ^        ^         ^         ^        ^       ^
              |        |          |        |        |         |       |         |       |         |        |        |         |         |        |       |
              0        8          16       24       0         8       16        24      0         8        16       24        0         8        16      24

1010101 000 1 000 101110101 000 101110101 000 11101110111 0000000 101110111 000 11101110111 000 1011101 000 10111010 1000 1110101 00000000000000000

1010101 000 1 000 101110101 000 101110101 000 11101110111 0000000 101110111 000 11101110111 000 1011101 000 10111010 1000 1110101 000000000000000



bits 101010100010001011101010001011101010001110111011100000001011101110001110111011100010111010001011101010001110101000000000000000


"""


def bits2int(bitstr):
	nr = 0
	if bitstr.startswith('1'):
		nr = -(2 ** (len(bitstr) - 1))
		bitstr = bitstr[1:]
	rev_bitstr = bitstr[::-1]
	for pwr, n in enumerate(rev_bitstr):
		nr += int(n) * (2 ** pwr)
	return nr


def int2bits(n, l=3):
	if n < 0:
		n = (2 ** l) + n
	result = bin(n)
	if 'b' in result:
		_, result = result.split('b')
	return result.zfill(l)


class Morse(object):
	@classmethod
	def encode_to_bits(cls, message):
		msg = message.upper()
		words = []
		for word in msg.split(' '):
			word_bits = []
			for c in word:
				word_bits.append(cls.alpha[c])
			words.append('000'.join(word_bits))
		result = '0000000'.join(words)
		return result

	@classmethod
	def encode(cls, message):
		result = []
		bits = cls.encode_to_bits(message)
		start = 0
		while start < len(bits):
			part = bits[start:start + 32]
			start += 32
			part = part.ljust(32, '0')
			result.append(bits2int(part))
		return result

	@classmethod
	def bits_to_letter(cls, bits):
		if not cls.alpha_rev:
			rev_dict = {}
			for k, v in cls.alpha.items():
				rev_dict[v] = k
			cls.alpha_rev = rev_dict
		bits = bits.strip('0')
		if bits:
			return cls.alpha_rev[bits]
		return ''

	@classmethod
	def bits_to_letters(cls, bits):
		letters = []
		letter_bits = bits.split('000')
		for bits in letter_bits:
			letters.append(cls.bits_to_letter(bits))
		return ''.join(letters)

	@classmethod
	def decode(cls, array):
		import sys
		sys.stderr.write('decode %s\n' % (array))
		bits = []
		for n in array:
			bits.append(int2bits(n, 32))
		bit_str = ''.join(bits)
		words = []
		words_bits = bit_str.split('0' * 7)
		for bits in words_bits:
			words.append(cls.bits_to_letters(bits))
		return ' '.join(words).strip()

	alpha = {
		'A': '10111',
		'B': '111010101',
		'C': '11101011101',
		'D': '1110101',
		'E': '1',
		'F': '101011101',
		'G': '111011101',
		'H': '1010101',
		'I': '101',
		'J': '1011101110111',
		'K': '111010111',
		'L': '101110101',
		'M': '1110111',
		'N': '11101',
		'O': '11101110111',
		'P': '10111011101',
		'Q': '1110111010111',
		'R': '1011101',
		'S': '10101',
		'T': '111',
		'U': '1010111',
		'V': '101010111',
		'W': '101110111',
		'X': '11101010111',
		'Y': '1110101110111',
		'Z': '11101110101',
		'0': '1110111011101110111',
		'1': '10111011101110111',
		'2': '101011101110111',
		'3': '1010101110111',
		'4': '10101010111',
		'5': '101010101',
		'6': '11101010101',
		'7': '1110111010101',
		'8': '111011101110101',
		'9': '11101110111011101',
		'.': '10111010111010111',
		',': '1110111010101110111',
		'?': '101011101110101',
		"'": '1011101110111011101',
		'!': '1110101110101110111',
		'/': '1110101011101',
		'(': '111010111011101',
		')': '1110101110111010111',
		'&': '10111010101',
		':': '11101110111010101',
		';': '11101011101011101',
		'=': '1110101010111',
		'+': '1011101011101',
		'-': '111010101010111',
		'_': '10101110111010111',
		'"': '101110101011101',
		'$': '10101011101010111',
		'@': '10111011101011101',
		' ': '0'}

	alpha_rev = None


def test_str(s):
	s = s.upper()
	arr = Morse.encode(s)
	r = Morse.decode(arr)
	if r == s:
		print('%s: ok' % (s))
	else:
		print('\n[%s] ERROR, gives\n[%s]\n%s\n\n' % (s, r, arr))

if 1:
	Test.assert_equals(Morse.encode('HELLO WORLD'), [-1440552402, -1547992901, -1896993141, -1461059584])
	Test.assert_equals(Morse.encode('EEEEEEEIE'), [-2004318070, 536870912])
	Test.assert_equals(Morse.decode([-1440552402, -1547992901, -1896993141, -1461059584]), 'HELLO WORLD')
	Test.assert_equals(Morse.decode([-2004318070, 536870912]), 'EEEEEEEIE')
	Test.assert_equals(Morse.decode([-341591154, -1573985566, -391643136]), 'CODEWARS')

	test_str('ABCDEF')
	test_str('QWERTYUIOP')

if 1:
	test_str('MNU9UB $@IS9 !"LNDWHSUT7KQ')
	test_str('MNU9UB $@IS9 !"LNDWHSUT7KQU')
	test_str('MNU9UB $@IS9 !"LNDWHSUT7KQU1')


#'MNU9UB $@IS9 !"LNDWHSUT7KQ'
#'MNU9UB $@IS9 !"LNDWHSUT7KQU'
