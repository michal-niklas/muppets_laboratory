import Test as test

def reverse_words(s):
	result = []
	word = []
	for c in s:
		if c.isspace():
			result.extend(word[::-1])
			word = []
			result.append(c)
		else:
			word.append(c)
	result.extend(word[::-1])
	return ''.join(result)


test.assert_equals(reverse_words('This is an example!'),'sihT si na !elpmaxe');
