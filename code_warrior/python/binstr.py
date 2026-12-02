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
	sign = 1
	if n < 0:
		n = (2 ** l) + n
	result = bin(n)
	print(result)
	if 'b' in result:
		_, result = result.split('b')
	print(result)
	return result.zfill(l)



def test(bit_str, expected):
	print('----')
	print('%s %d' % (bit_str, expected))
	if 0:
		r = bits2int(bit_str)
		if r == expected:
			print('bits2int ok, r=%d' % (r))
		else:
			print('bits2int ERROR!!! otrzymano %d, spodziewano sie %d' % (r, expected))
	if 1:
		r2 = int2bits(expected)
		if r2 == bit_str:
			print('int2bits ok, r=%s' % (r2))
		else:
			print('int2bits ERROR!!! otrzymano %s, spodziewano sie %s' % (r2, bit_str))
	print('----')



test('011', 3)
test('010', 2)
test('001', 1)
test('000', 0)
test('111', -1)
test('110', -2)
test('101', -3)
test('100', -4)

print(-1440552402)
print(bits2int('10101010001000101110101000101110'))
print(bits2int('10100011101110111000000010111011'))
print(bits2int('10100011101110111000000000010111'))




#Bit pattern   1010101 000 1 000 101110101 000 101110 101 000 11101110111 0000000 101110111 000 11101110111 000 1011101 000 10111010 1000 1110101 00000000000000000
#32-bit Value  -1,440,552,402                        | -1,547,992,901                    | -1,896,993,141                      | -1,461,059,584
