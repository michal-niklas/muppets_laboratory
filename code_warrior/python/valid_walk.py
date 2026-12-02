import Test as test


def isValidWalk(walk):
	walk = ''.join([s for s in walk if s in 'nsweNSWE'])
	walk = walk.lower()
	return len(walk) == 10 and walk.count('n') == walk.count('s') and walk.count('w') == walk.count('e')


test.assert_equals(isValidWalk('a'), False)
test.assert_equals(isValidWalk('nnnnnsssss'), True)
test.assert_equals(isValidWalk('wnnnnsssse'), True)
