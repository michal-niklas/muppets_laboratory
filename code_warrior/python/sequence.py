#import Test as test
import nose.tools as test


def get_function(sequence):
	"""a * x +/- b"""
	b = sequence[0]
	a = sequence[1] - b
	f = lambda(x): a * x + b
	for i in range(len(sequence)):
		if sequence[i] != f(i):
			return 'Non-linear sequence'
	return f


test.assert_equals(get_function([0, 1, 2, 3, 4])(5), 5, "Nope! Try again.")
test.assert_equals(get_function([0, -1, -2, -3, -4])(5), -5, "Nope! Try again.")
test.assert_equals(get_function([0, 3, 6, 9, 12])(10), 30, "Nope! Try again.")
test.assert_equals(get_function([1, 4, 7, 10, 13])(20), 61, "Nope! Try again.")
test.assert_equals(get_function([1, 4, 7, 10, 23])(20), 'Non-linear sequence', "Nope! Try again.")
test.assert_equals(get_function([-1, 4, 7, 10, 23])(20), 'Non-linear sequence', "Nope! Try again.")
test.assert_equals(get_function([1, 4, 7, 10, 13])(25), 'Non-linear sequence', "Nope! Try again.")
