import Test as test


def levenshtein(a, b):
	if a == b:
		return 0
	if not a:
		return len(b)
	if not b:
		return len(a)
	v0 = [i for i in range(len(b) + 1)]
	v1 = [0 for i in range(len(b) + 1)]
	for i in range(len(a)):
		v1[0] = i + 1
		for j in range(len(b)):
			cost = 0
			if a[i] != b[j]:
				cost = 1
			v1[j + 1] = min(v1[j] + 1, v0[j + 1] + 1, v0[j] + cost)
		for j in range(len(v0)):
			v0[j] = v1[j]
	return v1[-1]


test.assert_equals(levenshtein("ala", "ala"), 0)
test.assert_equals(levenshtein("granit", "granat"), 1)
test.assert_equals(levenshtein("kitten", "sitting"), 3)
test.assert_equals(levenshtein("marka", "ariada"), 4)
test.assert_equals(levenshtein("orczyk", "oracz"), 3)
