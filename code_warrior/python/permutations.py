import Test


def add_permutations(result_arr, head, tail):
	if not head:
		if tail not in result_arr:
			result_arr.append(tail)
	else:
		for i in range(len(head)):
			add_permutations(result_arr, head[0:i] + head[i + 1:], tail + head[i])


def permutations(s):
	result = []
	add_permutations(result, s, '')
	return result



def permutations(s):
	import itertools
	return list(set([''.join(x) for x in itertools.permutations(list(s))]))


Test.assert_equals(sorted(permutations('a')), ['a'])
Test.assert_equals(sorted(permutations('ab')), ['ab', 'ba'])
Test.assert_equals(sorted(permutations('aabb')), ['aabb', 'abab', 'abba', 'baab', 'baba', 'bbaa'])
