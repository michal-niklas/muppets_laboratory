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


def factor_num(n):
	result = []
	if is_prime(n):
		result.append([n, 1])
	else:
		p = 1
		while n != 1:
			cnt = 0
			p = next_prime(p)
			while n % p == 0:
				cnt += 1
				n = n / p
				if is_prime(n):
					result.append([n, 1])
					return
			if cnt > 0:
				result.append(p, cnt)


def is_valid_input(n):
	if type(n) is int or type(n) is long:
		if n > 0:
			return 1
	return 0


def getAllPrimeFactors(n):
	if not is_valid_input(n):
		return []
	if n == 1:
		return [1]
	result = []
	p = 1
	while n != 1:
		p = next_prime(p)
		while n % p == 0:
			result.append(p)
			n = n / p
			if is_prime(n):
				result.append(n)
				return result
	return result


def getUniquePrimeFactorsWithCount(n):
	if not is_valid_input(n):
		return [[], []]
	if n == 1:
		return [[1], [1]]
	factors = getAllPrimeFactors(n)
	prime_numbers = list(set(factors))
	prime_cnts = []
	for pn in prime_numbers:
		prime_cnts.append(factors.count(pn))
	return [prime_numbers, prime_cnts]


def getUniquePrimeFactorsWithProducts(n):
	if not is_valid_input(n):
		return []
	if n == 1:
		return [1]
	result = []
	prime_numbers, prime_cnts = getUniquePrimeFactorsWithCount(n)
	for i in range(len(prime_numbers)):
		result.append(prime_numbers[i] ** prime_cnts[i])
	return result


if 0:
	test.assert_equals(getAllPrimeFactors(0), [])
	test.assert_equals(getAllPrimeFactors(1), [1])
	test.assert_equals(getAllPrimeFactors(2), [2])
	test.assert_equals(getAllPrimeFactors(100), [2, 2, 5, 5])

if 0:
	test.assert_equals(getUniquePrimeFactorsWithCount(0), [[], []])
	test.assert_equals(getUniquePrimeFactorsWithCount(1), [[1], [1]])
	test.assert_equals(getUniquePrimeFactorsWithCount(2), [[2], [1]])
	test.assert_equals(getUniquePrimeFactorsWithCount(100), [[2, 5], [2, 2]])

if 1:
	test.assert_equals(getUniquePrimeFactorsWithProducts(0), [])
	test.assert_equals(getUniquePrimeFactorsWithProducts(1), [1])
	test.assert_equals(getUniquePrimeFactorsWithProducts(2), [2])
	test.assert_equals(getUniquePrimeFactorsWithProducts(100), [4, 25])
