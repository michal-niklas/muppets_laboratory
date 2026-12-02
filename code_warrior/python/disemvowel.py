import Test as test


def disemvowel(s):
	vovels = 'aeiou'
	vovels += vovels.upper()
	for c in vovels:
		s = s.replace(c, '')
	return s


test.assert_equals(disemvowel("This website is for losers LOL!"), "Ths wbst s fr lsrs LL!")
