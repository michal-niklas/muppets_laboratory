import Test as test


def compose(f, g):
	return lambda *args: f(g(*args))


add1 = lambda a: a + 1
this = lambda a: a

test.expect(compose(add1, this)(0) == 1)
