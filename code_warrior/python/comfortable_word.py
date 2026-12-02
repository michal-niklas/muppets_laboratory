import test

def comfortable_word(word):
	left = 'qwertasdfgzxcvb'
	right = 'yuiophjklnm'
	if len(word) > 1:
		rr = []
		for c in word:
			if left.find(c) >= 0:
				rr.append('l')
			elif right.find(c) >= 0:
				rr.append('r')
			else:
				rr.append('?')
		rrs = ''.join(rr)
		if 'rr' in rrs or 'll' in rrs:
			return False
	return True


test.describe("comfortable_words:")

test.it("should return True for comfortable words")
word = 'yams'
test.assert_equals(comfortable_word(word), True, '"{}" is a comfortable word!'.format(word))
word = ""
test.assert_equals(comfortable_word(word), True, '"{}" is a comfortable word!'.format(word))
word = "qpwoeirutyalskdjfhgmznxncnvnb"
test.assert_equals(comfortable_word(word), True, '"{}" is a comfortable word!'.format(word))

test.it("should return False for uncomfortable words")
word = 'test'
test.assert_equals(comfortable_word(word), False, '"{}" is NOT a comfortable word!'.format(word))
