import Test


addf = lambda x, y: x + y
subf = lambda x, y: x - y
mltf = lambda x, y: x * y
divf = lambda x, y: x / y

OPERATORS = {'+': addf, '-': subf, '*': mltf, '/': divf}


def calc(expr):
	last_arg = 0
	result = 0
	if expr:
		args = []
		itms = expr.strip().split(' ')
		for x in itms:
			if x in OPERATORS.keys():
				a2, a1 = args.pop(), args.pop()
				args.append(OPERATORS[x](a1, a2))
			else:
				args.append(float(x))
		result = args.pop()
	return result


Test.assert_equals(calc(""), 0, "Should work with empty string")
Test.assert_equals(calc("1 2 3"), 3, "Should parse numbers")
Test.assert_equals(calc("1 2 3.5"), 3.5, "Should parse float numbers")
Test.assert_equals(calc("1 3 +"), 4, "Should support addition")
Test.assert_equals(calc("1 3 *"), 3, "Should support multiplication")
Test.assert_equals(calc("1 3 -"), -2, "Should support subtraction")
Test.assert_equals(calc("4 2 /"), 2, "Should support division")
Test.assert_equals(calc("5 1 2 + 4 * + 3 -"), 14, "more complex")
