import Test as test

def service(score):
	s1, s2 = [int(x) for x in score.split(':')]
	s = s1 + s2
	if s > 40:
		if s % 4 < 2:
			return 'first'
		return 'second'
	if s % 10 < 5:
		return 'first'
	return 'second'

test.assert_equals(service("0:0"), "first", '0:0')
test.assert_equals(service("0:5"), "second", 'when the score is 0:5 it should be second player\'s turn')
test.assert_equals(service("5:5"), "first", 'when the score is 5:5 it should be first player\'s turn')
test.assert_equals(service("11:11"), "first", 'when the score is 11:11 it should be first player\'s turn')
test.assert_equals(service("14:15"), "second", 'when the score is 14:15 it should be second player\'s turn')
test.assert_equals(service("21:20"), "first", "21:20")
test.assert_equals(service("21:22"), "second", "21:22")
