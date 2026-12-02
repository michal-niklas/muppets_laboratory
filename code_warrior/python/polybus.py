import nose.tools as Test

"""
	1	2	3	4	5
1	A	B	C	D	E
2	F	G	H	I/J	K
3	L	M	N	O	P
4	Q	R	S	T	U
5	V	W	X	Y	Z
"""


def polybius(text):
	result = []
	for c in text:
		if c == 'J':
			c = 'I'
		c2 = c
		idx = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'.find(c)
		if idx >= 0:
			x = idx / 5 + 1
			y = idx % 5 + 1
			c2 = '%s%s' % (x, y)
		result.append(c2)
	return ''.join(result)

Test.assert_equals(polybius('A'), '11', 'A')
Test.assert_equals(polybius('B'), '12', 'B')
Test.assert_equals(polybius('CODEWARS'), '1334141552114243', 'CODEWARS')
Test.assert_equals(polybius('POLYBIUS SQUARE CIPHER'), '3534315412244543 434145114215 132435231542', 'POLYBIUS SQUARE CIPHER')
