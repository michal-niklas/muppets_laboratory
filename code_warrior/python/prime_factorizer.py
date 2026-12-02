import Test as test

import math

KNOWN_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, ]
MAX_CHECKED_PRIME = KNOWN_PRIMES[-1]


def is_prime(num):
	if num < 2:
		return False
	if num == 2:
		return True
	if num % 2 == 0:
		return False
	for i in range(3, int(math.sqrt(num)) + 1, 2):
		if num % i == 0:
			return False
	return True


def next_prime(n):
	global MAX_CHECKED_PRIME
	if n < 2:
		return 2
	try:
		idx = KNOWN_PRIMES.index(n)
		try:
			return KNOWN_PRIMES[idx + 1]
		except IndexError:
			pass
	except ValueError:
		pass
	i = MAX_CHECKED_PRIME
	while 1:
		i += 1
		#print('checking %d' % (i))
		MAX_CHECKED_PRIME = i
		if is_prime(i):
			KNOWN_PRIMES.append(i)
			if i > n:
				return i


class PrimeFactorizer:
	def __init__(self, n):
		print(n)
		self.n = int(n)
		self.factor = {}
		self.factor_num()

	def add_factor(self, p):
		try:
			self.factor[p] += 1
		except KeyError:
			self.factor[p] = 1

	def factor_num(self):
		if is_prime(self.n):
			self.factor = {self.n: 1}
		else:
			n = self.n
			p = 1
			while n != 1:
				p = next_prime(p)
				while n % p == 0:
					self.add_factor(p)
					n = n / p
					if is_prime(n):
						self.add_factor(n)
						return


def test_next_prime(n, ne):
	n2 = next_prime(n)
	if n2 == ne:
		ser = 'ok'
	else:
		ser = 'ERROR, ERROR, haslo nieprawidlowe, spodziewano sie %d' % ne
	print('next prime(%d)=%d\t%s' % (n, n2, ser))

test_next_prime(0, 2)
test_next_prime(2, 3)
test_next_prime(37, 41)
test_next_prime(97, 101)
test_next_prime(101, 103)

if 1:
	test.assert_equals(is_prime(0), False, '0 is not prime')
	test.assert_equals(is_prime(1), False, '1 is not prime')
	test.assert_equals(is_prime(2), True, '2 is prime')
	test.assert_equals(is_prime(3), True, '3 is prime')
	test.assert_equals(is_prime(4), False, '4 is not prime')
	test.assert_equals(is_prime(5), True, '5 is prime')
	test.assert_equals(is_prime(13), True, '13 is prime')
	test.assert_equals(is_prime(33), False, '33 is not prime')
	test.assert_equals(is_prime(101), True, '101 is not prime')

	if 1:
		test.assert_equals(is_prime(10000000001), False, '10000000001 is not prime')
		test.assert_equals(is_prime(27961 * 101 * 3541), False, 'x10000000001 is not prime')

	if 1:
		test.assert_equals(PrimeFactorizer(13).factor, {13: 1})
		test.assert_equals(PrimeFactorizer(24).factor, {2: 3, 3: 1})
		test.assert_equals(PrimeFactorizer(97).factor, {97: 1})
	if 1:
		test.assert_equals(PrimeFactorizer(101).factor, {101: 1})
		test.assert_equals(PrimeFactorizer(32767).factor, {7: 1, 31: 1, 151: 1})
		test.assert_equals(PrimeFactorizer(10000000001).factor, {27961: 1, 101: 1, 3541: 1})

print(KNOWN_PRIMES)
