DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'

FACTORIALS = {0: 1, 1: 1, 2: 2}


def factorial(i):
	if i < 1:
		return 1
	try:
		r = FACTORIALS[i]
	except KeyError:
		r = i * factorial(i - 1)
		FACTORIALS[i] = r
	return r


def dec_2_fact_string(nb):
	#print('dec_2_fact_string')
	result = []
	n = int(nb)
	#print(n)
	i = 0
	while n > 0:
		i += 1
		if i >= n:
			result.append(DIGITS[n])
			#print('d=%s' % (DIGITS[n]))
			break
		else:
			n, r = divmod(n, i)
			#print('---\n /%d   n=%d   r=%d' % (i, n, r))
			result.append(DIGITS[r])
			#print('d=%s' % (DIGITS[r]))
	return ''.join(reversed(result))


def fact_string_2_dec(string):
	r = 0
	for i, c in enumerate(reversed(string)):
		r += DIGITS.find(c) * factorial(i)
	return str(r)


# ----------------------


LETTERS = DIGITS

def dec_2_fact_string2(nbn):
	nb = int(nbn)
	digit_to_letter = dict(zip(range(37), LETTERS))
	i = 1
	r_lst = [0]
	while nb:
		i += 1
		nb, r = divmod(nb, i)
		r_lst.append(r)
	string = "".join(digit_to_letter[d] for d in r_lst)
	return string[::-1]


def fact_string_2_dec2(string):
	letter_to_digit = dict(zip(LETTERS, range(37)))
	factorial = 1
	num = 0
	for i, c in enumerate(string[::-1]):
		if i == 0:
			continue
		factorial *= i
		num += letter_to_digit[c] * factorial
	return str(num)



import codewars_test as test

def test_f(nd, nf):
	print('\n\n[%s] - [%s]' % (nd, nf))
	nf2 = dec_2_fact_string(nd)
	nf3 = dec_2_fact_string2(nd)
	print('  dec2f=%s' % (nf2))
	test.assert_equals(nf2, nf)
	test.assert_equals(nf2, nf3)
	nd2 = fact_string_2_dec(nf2)
	nd3 = fact_string_2_dec2(nf2)
	print('  f2dec=%s' % (nd2))
	test.assert_equals(nd2, nd)
	test.assert_equals(nd2, nd3)


def main():
	test_f('463', '341010')
	test_f('719', '543210')
	test_f('3628799', '9876543210')
	test_f('3628800', 'A000000000')
	if 0:
		print('f2dec')
		#                         123456789
		nd1 = fact_string_2_dec('A000000000')
		print(nd1)
		nf2 = dec_2_fact_string(nd1)
		print(nf2)

main()
