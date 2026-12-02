import Test

def valid_parentheses(string):
	level = 0
	for c in string:
		if c == '(':
			level += 1
		elif c == ')':
			level -= 1
			if level < 0:
				return False
	return level == 0


Test.assert_equals(valid_parentheses("  ("),False)
Test.assert_equals(valid_parentheses(")test"),False)
Test.assert_equals(valid_parentheses(""),True)
Test.assert_equals(valid_parentheses("hi())("),False)
Test.assert_equals(valid_parentheses("hi(hi)()"),True)

