def likes(names):
	if len(names) < 1:
		return 'no one likes this'
	if len(names) == 1:
		return '%s likes this' % names[0]
	if len(names) == 2:
		return '%s and %s like this' % (names[0], names[1])
	if len(names) == 3:
		return '%s, %s and %s like this' % (names[0], names[1], names[2])
	return '%s, %s and %d others like this' % (names[0], names[1], len(names) - 2)


import codewars_test as test


@test.it('Basic tests')
def _():
	test.assert_equals(likes([]), 'no one likes this')
	test.assert_equals(likes(['Peter']), 'Peter likes this')
	test.assert_equals(likes(['Jacob', 'Alex']), 'Jacob and Alex like this')
	test.assert_equals(likes(['Max', 'John', 'Mark']), 'Max, John and Mark like this')
	test.assert_equals(likes(['Alex', 'Jacob', 'Mark', 'Max']), 'Alex, Jacob and 2 others like this')
