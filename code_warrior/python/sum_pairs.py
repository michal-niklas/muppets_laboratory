import time

import Test as test


def sum_pairs(ints, s):
	checked = {}
	for x in ints:
		k2 = s - x
		if k2 in checked.keys():
			return [k2, x]
		checked[x] = 1
	return None


def test_case(ints, s, expected, desc=None):
	t0 = time.time()
	r = test.assert_equals(sum_pairs(ints, s), expected)
	t2 = time.time()
	if r or desc is None:
		desc = ''
	print('\t%s\t\t%.3f s' % (desc, t2 - t0))


def test2():
	l10000000 = [x for x in range(10000000)]
	test.expect(sum_pairs(l10000000, 10) == [4, 6], "big list!!!")


def test_basic():
	l1 = [1, 4, 8, 7, 3, 15]
	l2 = [1, -2, 3, 0, -6, 1]
	l3 = [20, -13, 40]
	l4 = [1, 2, 3, 4, 1, 0]
	l5 = [10, 5, 2, 3, 7, 5]
	l6 = [4, -2, 3, 3, 4]
	l7 = [0, 2, 0]
	l8 = [5, 9, 13, -3]

	test.describe("Testing For Sum of Pairs")
	t0 = time.time()
	test_case(l1, 8, [1, 7], "Basic: %s should return [1, 7] for sum = 8" % l1)
	test_case(l2, -6, [0, -6], "Negatives: %s should return [0, -6] for sum = -6" % l2)
	test_case(l3, -7, None, "No Match: %s should return None for sum = -7" % l3)
	test_case(l4, 2, [1, 1], "First Match From Left: %s should return [1, 1] for sum = 2 " % l4)
	test_case(l5, 10, [3, 7], "First Match From Left REDUX!: %s should return [3, 7] for sum = 10 " % l5)
	test_case(l6, 8, [4, 4], "Duplicates: %s should return [4, 4] for sum = 8" % l6)
	test_case(l7, 0, [0, 0], "Zeroes: %s should return [0, 0] for sum = 0" % l7)
	test_case(l8, 10, [13, -3], "Subtraction: %s should return [13, -3] for sum = 10" % l8)
	t2 = time.time()
	print('\tbasic test %.3f s' % (t2 - t0))


def test_module():
	test_basic()

	if 1:
		max_elems = 10 * 1000 * 1000

		t0 = time.time()
		test.expect(sum_pairs([x for x in range(max_elems)], 10) == [4, 6], "big list!!!")
		t2 = time.time()
		print('\tbig test 1 (%d el) %.3f s' % (max_elems, t2 - t0))

		t0 = time.time()
		test.expect(sum_pairs([9 for x in range(max_elems)], 11) is None, "big list!!!")
		t2 = time.time()
		print('\tbig test 2 (%d el) %.3f s' % (max_elems, t2 - t0))

		t0 = time.time()
		test.expect(sum_pairs([x for x in range(max_elems)], 100) == [49, 51], "big list!!!")
		t2 = time.time()
		print('\tbig test 3(%d el) %.3f s' % (max_elems, t2 - t0))

		test2()


test_module()
