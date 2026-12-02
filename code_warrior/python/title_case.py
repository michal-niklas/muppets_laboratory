import Test


def title_case(title, minor_words=''):
	title = title.strip()
	if not title:
		return ''
	words_arr = title.lower().split()
	minor_words_arr = minor_words.lower().split()
	title_words = [s if s in minor_words_arr else s.capitalize() for s in words_arr]
	title_words[0] = title_words[0].capitalize()
	return ' '.join(title_words)


Test.assert_equals(title_case(''), '')
Test.assert_equals(title_case('a clash of KINGS', 'a an the of'), 'A Clash of Kings')
Test.assert_equals(title_case('THE WIND IN THE WILLOWS', 'The In'), 'The Wind in the Willows')
Test.assert_equals(title_case('the quick brown fox'), 'The Quick Brown Fox')
