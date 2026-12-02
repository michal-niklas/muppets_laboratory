import Test as test

ORD_START = ord('a')

HIGH_WORDS = {}

def high_word(wrd):
	try:
		return HIGH_WORDS[wrd]
	except KeyError:
		r = 0
		for c in wrd:
			r += ord(c) - ORD_START + 1
		HIGH_WORDS[wrd] = r
		return r

def high(x):
	wrds = x.split()
	highest = -1
	result = None
	for wrd in wrds:
		h = high_word(wrd)
		if h > highest:
			highest = h
			result = wrd
	return result


test.assert_equals(high('man i need a taxi up to ubud'), 'taxi')
test.assert_equals(high('what time are we climbing up the volcano'), 'volcano')
test.assert_equals(high('take me to semynak'), 'semynak')
test.assert_equals(high('aa b'), 'aa')
test.assert_equals(high('b aa'), 'b')
test.assert_equals(high('bb d'), 'bb')
test.assert_equals(high('d bb'), 'd')
test.assert_equals(high("aaa b"), "aaa")
