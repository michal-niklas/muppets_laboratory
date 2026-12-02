import Test

import re
from re import findall


def flesch_kincaid(text):
	"""(0.39 * average number of words per sentence) + (11.8 * average number of syllables per word) - 15.59"""
	text = text.strip()
	if not text:
		return 0.00
	s = text
	print(s)
	#sentences = max(s.count('.') + s.count('?') + s.count('!'), 1)
	sentences = max(s.count('.') + s.count('!'), 1)
	s = s.lower()
	s = re.sub(r'[^a-z]', ' ', s)
	s = re.sub(r'\s+', ' ', s)
	words = max(s.count(' '), 1)
	s = re.sub(r'[aeiou]+', 'A', s)
	vowels = s.count('A')
	#print('"%s" (%s): sentences: %d,   words=%d,   syllabes=%d' % (text, s, sentences, words, vowels))
	r = (0.39 * words / sentences) + (11.8 * vowels / words) - 15.59
	return float('%.02f' % (r))


Test.assert_equals(flesch_kincaid("The turtle is leaving."),3.67)
Test.assert_equals(flesch_kincaid("A good book is hard to find."),-1.06)
#remember to use the average number of word BY SENTENCE; below: 2 sentences
Test.assert_equals(flesch_kincaid("To be or not to be. That is the question."),-0.66)
Test.assert_equals(flesch_kincaid("Jumps cute jumps cover? Ubercuteness soft cover sweet cat sleeps? Purrs sweet."), 7.77)


"""
(0.39 * w / s) + (11.8 * v / w) - 15.59 = 7.77
(0.39 * w / s) + (11.8 * v / w) = 23.36



"""
