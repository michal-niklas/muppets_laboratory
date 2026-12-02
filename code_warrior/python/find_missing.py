import Test as test

import collections


def find_missing(sequence):
	diff = sequence[1] - sequence[0]
	diffs = collections.defaultdict(int)
	for i in range(len(sequence) - 1):
		diffs[sequence[i + 1] - sequence[i]] += 1
		if i > 3:
			break
	for kn in diffs.keys():
		if diffs[kn] > 1:
			diff = kn
			break
	for i in range(len(sequence) - 1):
		if sequence[i + 1] - sequence[i] != diff:
			return sequence[i] + diff
	return None

test.assert_equals(find_missing([1, 2, 3, 4, 6, 7, 8, 9]), 5)
