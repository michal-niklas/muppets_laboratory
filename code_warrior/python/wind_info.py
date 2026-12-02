# http://www.codewars.com/kata/542c1a6b25808b0e2600017c/train/python

import Test as test

import math


def wind_info(runway, wind_direction, wind_speed):
	runway_degrees = int(runway[0]) * 100 + int(runway[1]) * 10
	angle_d = wind_direction - runway_degrees
	a = math.radians(angle_d)
	hw = round(math.cos(a) * wind_speed)
	cw = round(math.sin(a) * wind_speed)
	hw_prefix = 'Head'
	if hw < 0:
		hw_prefix = 'Tail'
	cw_postfix = 'right'
	if cw < 0:
		cw_postfix = 'left'
	return "%swind %d knots. Crosswind %d knots from your %s." % (hw_prefix, math.fabs(hw), math.fabs(cw), cw_postfix)


test_data = [
	(("18", 170, 15), "Headwind 15 knots. Crosswind 3 knots from your left."),
	(("18", 210, 14), "Headwind 12 knots. Crosswind 7 knots from your right."),
	(("22L", 160, 14), "Headwind 7 knots. Crosswind 12 knots from your left."),
	(("18", 70, 15), "Tailwind 5 knots. Crosswind 14 knots from your left."),
	(("18", 0, 15), "Tailwind 15 knots. Crosswind 0 knots from your right."),
	(("27", 0, 15), "Headwind 0 knots. Crosswind 15 knots from your right."),
	]
map(lambda t: test.assert_equals(wind_info(*t[0]), t[1]), test_data)
