import Test

import string

def is_pangram(s):
	s = s.lower()
	for c in string.lowercase:
		if not c in s:
			return False
	return True


pangram = "The quick, brown fox jumps over the lazy dog!"
Test.assert_equals(is_pangram(pangram), True)
    
