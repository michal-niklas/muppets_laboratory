import Test as test

import math


class Vector:
	def __init__(self, arr):
		self.arr = arr

	def __str__(self):
		s = ','.join([str(n) for n in self.arr])
		return '(%s)' % (s)

	def check_size(self, v):
		if len(self.arr) != len(v.arr):
			raise IndexError("Vectors of different size")

	def add(self, v):
		self.check_size(v)
		a = self.arr[:]
		for i in range(len(v.arr)):
			a[i] += v.arr[i]
		return Vector(a)

	def subtract(self, v):
		self.check_size(v)
		a = self.arr[:]
		for i in range(len(v.arr)):
			a[i] -= v.arr[i]
		return Vector(a)

	def dot(self, v):
		self.check_size(v)
		return sum([x * y for x, y in zip(self.arr, v.arr)])

	def norm(self):
		return math.sqrt(sum([x * x for x in self.arr]))

	def __cmp__(self, v):
		if len(self.arr) != len(v.arr):
			return -1
		for i in range(len(self.arr)):
			if self.arr[i] != v.arr[i]:
				return -1
		return 0

	def equals(self, v):
		return self.arr == v.arr


def test_module():
	a = Vector([1, 2, 3])
	b = Vector([3, 4, 5])
	c = Vector([5, 6, 7, 8])

	test.assert_equals(a.add(b), Vector([4, 6, 8]))
	test.assert_equals(a.subtract(b), Vector([-2, -2, -2]))
	test.assert_equals(a.dot(b), 26)   # should return 1*3+2*4+3*5 = 26
	test.assert_equals(a.norm(), math.sqrt(14))  # should return sqrt(1^2+2^2+3^2)=sqrt(14)
	try:
		a.add(c)   # raises an exception
		print('add ERROR!!!')
	except:
		print('add exception ok')

test_module()
