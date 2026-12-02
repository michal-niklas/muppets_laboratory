import codewars_test as test

def evens_and_odds(n):
	if n % 2 == 0:
		return bin(n)[2:]
	return hex(n)[2:]


test.assert_equals(evens_and_odds(2),'10')
test.assert_equals(evens_and_odds(13),'d')
