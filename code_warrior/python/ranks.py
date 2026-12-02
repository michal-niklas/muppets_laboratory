import Test

import collections


def ranks(a):
	ranks_cnt = collections.defaultdict(int)
	rank = {}
	for x in a:
		ranks_cnt[x] += 1
	r = 1
	for x in sorted(ranks_cnt.keys(), reverse=True):
		rank[x] = r
		r += ranks_cnt[x]
	return [rank[x] for x in a]


Test.assert_equals(ranks([]), [])
Test.assert_equals(ranks([2]), [1])
Test.assert_equals(ranks([2, 2]), [1, 1])
Test.assert_equals(ranks([3, 3, 3, 3, 3, 5, 1]), [2, 2, 2, 2, 2, 1, 7])
Test.assert_equals(ranks([9, 3, 6, 10]), [2, 4, 3, 1])
