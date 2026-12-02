import Test as test

def spot_diff(s1, s2):
	result = []
	if s1 != s2 and len(s1) == len(s2):
		for i in range(len(s1)):
			if s1[i] != s2[i]:
				result.append(i)
	return result

test.describe('Example Tests')
test.assert_equals(spot_diff('abcdefg', 'abcqetg'), [3, 5], 'Whoops!')
test.assert_equals(spot_diff('Hello World!', 'hello world.'), [0, 6, 11], 'Capitalization and punctuation matter!')
test.assert_equals(spot_diff('FixedGrey', 'FixedGrey'), [], 'Should return [] if the strings are the same!')
