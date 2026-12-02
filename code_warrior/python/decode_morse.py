# http://www.codewars.com/kata/54b724efac3d5402db00065e/train/python

import Test as test

import re

# http://ascii-table.com/morse-code.php
MORSE_ENCODING = """
SOS	...---...
A	.-
B	-...
C	-.-.
D	-..
E	.
F	..-.
G	--.
H	....
I	..
J	.---
K	-.-
L	.-..
M	--
N	-.
O	---
P	.--.
Q	--.-
R	.-.
S	...
T	-
U	..-
V	...-
W	.--
X	-..-
Y	-.--
Z	--..
0	-----
1	.----
2	..---
3	...--
4	....-
5	.....
6	-....
7	--...
8	---..
9	----.

!	-.-.--
.	.-.-.-
,	---..--
;	---...
?	..--..
'	.----.
-	-....-
/	-..-.
(	-.--.-
"	.-..-.
@	.--.-.
=	-...-
ERROR	.......
"""


class MorseCode():
	def __init__(self):
		self.MORSE_DECODER = {}
		self.MORSE_ENCODER = {}
		lines = MORSE_ENCODING.split('\n')
		for line in lines:
			line = line.strip()
			if line:
				sign, morse_seq = line.split('\t', 1)
				self.MORSE_ENCODER[sign] = morse_seq
				self.MORSE_DECODER[morse_seq] = sign

	def morse_decode_letter(self, c):
		try:
			return self.MORSE_DECODER[c]
		except KeyError:
			return c

	def morse_decode_word(self, word):
		result = []
		for c in word.split():
			result.append(self.morse_decode_letter(c))
		return ''.join(result)

	def morse_decode(self, morse_code):
		words = re.split(' {2,}', morse_code.strip())
		result = []
		for word in words:
			result.append(self.morse_decode_word(word))
		return (' '.join(result)).strip()


def decodeMorse(morseCode):
	mc = MorseCode()
	return mc.morse_decode(morseCode)


def decodeBits1(bits):
	print('data: [%s]' % (bits))
	result = bits
	result = result.replace('00' * 7, '   ')
	result = result.replace('00' * 3, ' ')
	result = result.replace('11' * 3, '-')
	result = result.replace('11' * 1, '.')
	result = result.replace('0', '')
	print('result: [%s]\n' % (result))
	return result

def decodeBits(bits):
	bits = bits.strip('0')
	if not bits:
		return ''
	arr0 = [s for s in bits.split('1') if s]
	arr1 = [s for s in bits.split('0') if s]
	arr = arr0 + arr1
	arr.sort(key=len)
	unit_len = len(arr[0])
	dot = '1' * unit_len
	dash = dot * 3
	#print('arr: %s' % repr(arr))
	#print('data: [%s], ul=%d, dot=[%s], dash=[%s]' % (bits, unit_len, dot, dash))
	result = bits
	result = result.replace('0' * unit_len * 7, '   ')
	result = result.replace('0' * unit_len * 3, ' ')
	if dot != dash:
		result = result.replace(dash, '-')
	result = result.replace(dot, '.')
	result = result.replace('0', '')
	result = result.replace('1', '.')
	#print('result: [%s]\n' % (result))
	return result


test.assert_equals(decodeMorse('.... . -.--   .--- ..- -.. .'), 'HEY JUDE')
test.assert_equals(decodeMorse('...---...'), 'SOS')

test.assert_equals(decodeMorse(decodeBits('1100110011001100000011000000111111001100111111001111110000000000000011001111110011111100111111000000110011001111110000001111110011001100000011')), 'HEY JUDE')

def test_bits(bits, expected):
	print('-----\n\ntest_bits(%s, %s)' % (bits, expected))
	test.assert_equals(decodeMorse(decodeBits(bits)), expected)

test_bits('111', 'E')
test_bits('1111111', 'E')
test_bits('110011', 'I')
test_bits('111000111', 'I')
test_bits('111110000011111', 'I')
test_bits('111000000000111', 'EE')
test_bits('111000111000111', 'S')
test_bits('1110111', 'M')
test_bits('11111100111111', 'M')



"""
1100110011001100000011000000111111001100111111001111110000000000000011001111110011111100111111000000110011001111110000001111110011001100000011

11001100110011  .... H
000000          space
11             . E
000000             space
11111100110011111100111111 Y
00000000000000 end of word
11001111110011111100111111
000000
11001100111111
000000
11111100110011
000000
11




data: [111], ul=1, arr=[['111']]
Got 'T', expected 'E'

data: [1111111], ul=2, arr=[['1111111']]
Got 'N', expected 'E'

data: [110011], ul=1, arr=[['11', '', '11']]
Got 'H', expected 'I'


data: [111000111], ul=1, arr=[['111', '', '', '111']]
Got 'TT', expected 'I'

data: [111110000011111], ul=1, arr=[['11111', '', '', '', '', '11111']]
Got 'DD', expected 'I'

data: [111000000000111], ul=1, arr=[['111', '', '', '', '', '', '', '', '', '111']]
Got 'T T', expected 'EE'

data: [111000111000111], ul=1, arr=[['111', '', '', '111', '', '', '111']]
Got 'TTT', expected 'S'


"""
