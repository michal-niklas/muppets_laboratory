import Test as test

B64DIGITS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'


def base64_to_base10(s):
	r = 0
	for c in s:
		idx = B64DIGITS.index(c)
		r *= 64
		r += idx
	return r


test.assert_equals(base64_to_base10("A"  ), 0    )
test.assert_equals(base64_to_base10("/"  ), 63   )
test.assert_equals(base64_to_base10("BA" ), 64   )
test.assert_equals(base64_to_base10("//" ), 4095 )
test.assert_equals(base64_to_base10("WIN"), 90637)
