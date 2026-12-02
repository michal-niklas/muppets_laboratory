import codewars_test as test

def solution(s):
	result = []
	for c in s:
		if c.isupper():
			result.append(' ')
		result.append(c)
	return ''.join(result)


test.assert_equals(solution("helloWorld"), "hello World")
test.assert_equals(solution("camelCase"), "camel Case")
test.assert_equals(solution("breakCamelCase"), "break Camel Case")
