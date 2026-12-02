import sys
import nose.tools as Test


def log(s):
	print(s)


# Should return triangle type:
#  0 : if triangle cannot be made with given sides
#  1 : acute triangle
#  2 : right triangle
#  3 : obtuse triangle


def triangle_type(a, b, c):
	sides = [a, b, c]
	sides.sort()
	a, b, c = sides
	if a + b <= c:
		return 0
	ab2 = a*a + b*b
	c2 = c*c
	if ab2 > c2:
		return 1
	if ab2 < c2:
		return 3
	return 2
  
Test.assert_equals(triangle_type(7,3,2), 0) # Not triangle
Test.assert_equals(triangle_type(2,4,6), 0) # Not triangle
Test.assert_equals(triangle_type(8,5,7), 1) # Acute
Test.assert_equals(triangle_type(3,4,5), 2) # Right
Test.assert_equals(triangle_type(7,12,8), 3) # Obtuse
  
"""
5, 7, 8 - acute

25+49=75
 64

7, 8, 12 - obtuse
49 + 64 = 113

 144
"""
