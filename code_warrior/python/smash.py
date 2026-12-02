import Test as test


def smash(words):
	return ' '.join(words)


test.assert_equals(smash(["hello"]), "hello")
test.assert_equals(smash(["hello", "world"]), "hello world")
