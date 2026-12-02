from random import choice
from string import ascii_uppercase

import Test

def run_length_encoding(s):
	result = []
	if s:
		last_c = s[0]
		last_cnt = 1
		for i in range(1, len(s)):
			c = s[i]
			if c == last_c:
				last_cnt += 1
			else:
				result.append([last_cnt, last_c])
				last_cnt = 1
				last_c = c
		result.append([last_cnt, last_c])
	return result

def random_string(n):
	return ''.join(choice(ascii_uppercase) for _ in xrange(n))

Test.assert_equals(run_length_encoding(''), [])
Test.assert_equals(run_length_encoding("abc"), [[1,'a'],[1,'b'],[1,'c']])
Test.assert_equals(run_length_encoding("aab"), [[2,'a'],[1,'b']])
Test.assert_equals(run_length_encoding("hello world!"),
	[[1,'h'],[1,'e'],[2,'l'],[1,'o'],[1,' '],[1,'w'],[1,'o'],[1,'r'],[1,'l'],[1,'d'],[1,'!']])
Test.assert_equals(run_length_encoding("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbb"),
	[[34,'a'], [3,'b']])
Test.assert_equals(
	run_length_encoding("WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWW"),
		[[12,'W'],[1,'B'],[12,'W'],[3,'B'],[24,'W'],[1,'B'],[14,'W']]
	)

def inverse_rle(arr):
	return ''.join(c*n for n, c in arr)
for _ in xrange(100):
	s = random_string(20)
	Test.assert_equals(inverse_rle(run_length_encoding(s)), s)
