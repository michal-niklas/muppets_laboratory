import Test

# http://stackoverflow.com/questions/40122307/algorithm-to-figure-out-if-a-list-of-words-form-a-word-square

def word_square(letters):
	letters_cnt = {}
	for c in letters:
		cnt = letters.count(c)
		if cnt % 2 != 0:
			try:
				letters_cnt[cnt] += 1
			except KeyError:
				letters_cnt[cnt] = 1
	print(letters)
	print(''.join(sorted(list(letters))))
	print(letters_cnt)
	return False


Test.describe("Basic tests")
Test.assert_equals(word_square("BITICETEN"), True)
Test.assert_equals(word_square("SATORAREPOTENETOPERAROTAS"), True)
Test.assert_equals(word_square("CARDAREAREARDART"), True)
Test.assert_equals(word_square("AAAAACEEELLRRRTT"), True)
Test.assert_equals(word_square("AAACCEEEEHHHMMTT"), True)
Test.assert_equals(word_square("GHBEAEFGCIIDFHGG"), True)

Test.assert_equals(word_square("NOTSQUARE"), False)
Test.assert_equals(word_square("CODEWARS"), False)
Test.assert_equals(word_square("AAACCEEEEHHHMMTTXXX"), False)
Test.assert_equals(word_square("ABCD"), False)

"""
ABCD
BADC
CDAB
DCBA

"""
