import Test


def multiplies(n, max_nr):
	r = [x * n for x in range(1, max_nr / n + 1)]
	if r[-1] == max_nr:
		r = r[:-1]
	return r


def solution1(max_nr):
	result = []
	for n in (3, 5):
		result.extend(multiplies(n, max_nr))
	return sum(list(set(result)))


def solution(max_nr):
	r = 0
	for i in range(3, max_nr, 1):
		if i % 3 == 0 or i % 5 == 0:
			r += i
	return r

Test.assert_equals(solution(6), 8)
Test.assert_equals(solution(4), 3)
Test.assert_equals(solution(10), 23)
