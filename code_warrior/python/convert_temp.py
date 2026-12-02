import Test as test


"""
possible scale inputs:
	"C"  for Celsius
	"F"  for Fahrenheit
	"K"  for Kelvin
	"R"  for Rankine
	"De" for Delisle
	"N"  for Newton
	"Re" for Reaumur
	"Ro" for Romer
"""


def to_celsius(temp, from_scale):
	tc = temp
	if from_scale != 'C':
		if from_scale == 'F':
			tc = (temp - 32.0) * 5.0 / 9.0
		elif from_scale == 'K':
			tc = temp - 273.15
		elif from_scale == 'R':
			tc = (temp - 491.67) * 5.0 / 9.0
		elif from_scale == 'De':
			tc = 100.0 - temp * 2.0 / 3.0
		elif from_scale == 'N':
			tc = temp * 100.0 / 33.0
		elif from_scale == 'Re':
			tc = temp * 5.0 / 4.0
		elif from_scale == 'Ro':
			tc = (temp - 7.5) * 40.0 / 21.0
	return tc


def from_celsius(tc, to_scale):
	t = tc
	if to_scale != 'C':
		if to_scale == 'F':
			t = tc * 9.0 / 5.0 + 32.0
		elif to_scale == 'K':
			t = tc + 273.15
		elif to_scale == 'R':
			t = (tc + 273.15) * 9.0 / 5.0
		elif to_scale == 'De':
			t = (100.0 - tc) * 3.0 / 2.0
		elif to_scale == 'N':
			t = tc * 33.0 / 100.0
		elif to_scale == 'Re':
			t = tc * 4.0 / 5.0
		elif to_scale == 'Ro':
			t = tc * 21.0 / 40.0 + 7.5
	return t


def convert_temp(temp, from_scale, to_scale):
	r = temp
	if from_scale != to_scale:
		tc = to_celsius(temp, from_scale)
		r = from_celsius(tc, to_scale)
	return int(round(r))


test.assert_equals(convert_temp(100, "C", "F"), 212)
test.assert_equals(convert_temp(-30, "De", "K"), 393)
test.assert_equals(convert_temp(40, "Re", "C"), 50)
test.assert_equals(convert_temp(60, "De", "F"), 140)
test.assert_equals(convert_temp(373.15, "K", "N"), 33)
test.assert_equals(convert_temp(666, "K", "K"), 666)
