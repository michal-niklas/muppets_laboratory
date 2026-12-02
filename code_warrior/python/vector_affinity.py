import Test as test

def vector_affinity(a, b):
	if a == b:
		return 1.0
	max_cnt = max(len(a), len(b))
	common_cnt = 0
	for (x, y) in zip(a, b):
		if x == y:
			common_cnt += 1
	return float(common_cnt) / max_cnt


test.assert_equals(vector_affinity([1,2,3], [1,2,3,4,5]), 0.6)
test.assert_equals(vector_affinity([1,2,3,4], [1,2,3,5]), 0.75)
test.assert_equals(vector_affinity([6,6,6,6,6,6], [6]), 1.0/6.0)
test.assert_equals(vector_affinity([None], [None]), 1.0)
test.assert_equals(vector_affinity([None], []), 0.0)
test.assert_equals(vector_affinity([None], [None, None]), 0.5)
test.assert_equals(vector_affinity([], []), 1.0)
