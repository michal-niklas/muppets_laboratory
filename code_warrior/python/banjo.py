import Test as test

def areYouPlayingBanjo(name):
	if name and name[0] in 'rR':
		return '%s plays banjo' % (name)
	return '%s does not play banjo' % (name)


test.assert_equals(areYouPlayingBanjo("martin"), "martin does not play banjo")
test.assert_equals(areYouPlayingBanjo("Rikke"), "Rikke plays banjo")
