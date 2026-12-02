def power(s):
	"""Computes all of the sublists of s
	power([1,2,3])
	# => [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
	"""
	max_size = 2 ** len(s)
	result = [[]]
	while len(result) < max_size:
		for itm in s:
			last_r = result[:]
			for o in last_r:
				new_r = o[:]
				new_r.append(itm)
				if new_r not in result:
					result.append(new_r)
	return result


def show_result(s):
	print('\n\n\n%s\n%s' % (s, power(s)))


def main():
	show_result([])
	show_result([1, ])
	show_result([1, 2])
	show_result([1, 2, 3])


main()
