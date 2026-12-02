import Test

class add(int):
	def __call__(self, n):
		return add(self + n)


Test.assert_equals(add(1), 1)
Test.assert_equals(add(1)(2), 3)
Test.assert_equals(add(1)(2)(3), 6)
