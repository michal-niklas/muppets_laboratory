import Test as test


def get_color_val(x):
	if x < 0:
		return 0
	if x > 255:
		return 255
	return x


def get_color_hex(x):
	return '%02X' % get_color_val(x)


def rgb(r, g, b):
	return get_color_hex(r) + get_color_hex(g) + get_color_hex(b)


test.assert_equals(rgb(0,0,0),"000000", "testing zero values")
test.assert_equals(rgb(1,2,3),"010203", "testing near zero values")
test.assert_equals(rgb(255,255,255), "FFFFFF", "testing max values")
test.assert_equals(rgb(254,253,252), "FEFDFC", "testing near max values")
test.assert_equals(rgb(-20,275,125), "00FF7D", "testing out of range values")
