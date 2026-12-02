def make_readable(seconds):
	mm, ss = divmod(seconds, 60)
	hh, mm = divmod(mm, 60)
	return '%02d:%02d:%02d' % (hh, mm, ss)


import codewars_test as test


test.assert_equals(make_readable(0), "00:00:00")
test.assert_equals(make_readable(5), "00:00:05")
test.assert_equals(make_readable(60), "00:01:00")
test.assert_equals(make_readable(86399), "23:59:59")
test.assert_equals(make_readable(359999), "99:59:59")
