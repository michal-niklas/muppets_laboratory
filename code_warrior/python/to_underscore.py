import Test as test


def to_underscore(s):
	result = []
	s = str(s)
	for c in s:
		if c.isupper():
			if result:
				result.append('_')
			result.append(c.lower())
		else:
			result.append(c)
	return ''.join(result)


test.assert_equals(to_underscore('TestController'), 'test_controller', 'TestController should equal test_controller')
