import Test as test

"""
hr: 12 = 2 * pi

"""

import math


def handAngle(hours, minutes):
	hr_min = (hours % 12) + (minutes / 60.0)
	hr_ang = (2 * math.pi * hr_min) / 12.0
	m_ang = (2 * math.pi * minutes) / 60.0
	ang_diff = abs(m_ang - hr_ang)
	if ang_diff > math.pi:
		ang_diff = 2 * math.pi - ang_diff
	return ang_diff

def deg_to_rad(alfa):
	return math.pi / 180.0 * alfa

def rad_to_deg(alfa):
	"""pi = 90"""
	return 180.0 * alfa / math.pi

print(rad_to_deg(1.0472))
print(rad_to_deg(2.0944))

test.assert_equals(handAngle(1, 0), deg_to_rad(30))
test.assert_equals(handAngle(2, 0), deg_to_rad(60))
test.assert_equals(handAngle(3, 0), deg_to_rad(90))
test.assert_equals(handAngle(4, 0), deg_to_rad(120))
test.assert_equals(handAngle(5, 0), deg_to_rad(150))
test.assert_equals(handAngle(6, 0), deg_to_rad(180))
test.assert_equals(handAngle(7, 0), deg_to_rad(150))
test.assert_equals(handAngle(8, 0), deg_to_rad(120))
test.assert_equals(handAngle(9, 0), deg_to_rad(90))
test.assert_equals(handAngle(10, 0), deg_to_rad(60))
test.assert_equals(handAngle(11, 0), deg_to_rad(30))
test.assert_equals(handAngle(12, 0), deg_to_rad(0))
test.assert_equals(handAngle(15, 0), deg_to_rad(90))
test.assert_equals(handAngle(18, 0), deg_to_rad(180))
test.assert_equals(handAngle(21, 0), deg_to_rad(90))
