import Test as test

PAIR = {')': '(', ']': '[', '}': '{'}


def validBraces(s):
	stack = []
	for c in s:
		if c in '([{':
			stack.append(c)
		if c in ')]}':
			if stack and stack[-1] == PAIR[c]:
				stack = stack[:-1]
			else:
				return False
	return len(stack) == 0


test.expect(validBraces("()"), True)
test.expect(not validBraces("[(])"), False)
