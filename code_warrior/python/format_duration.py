import Test as test


def add_plurar(arr, n, name):
	if n < 1:
		return
	if n == 1:
		arr.append('1 %s' % (name))
	else:
		arr.append('%s %ss' % (n, name))


def format_output_arr(arr):
	if len(arr) == 0:
		return ''
	if len(arr) == 1:
		return arr[0]
	if len(arr) == 2:
		return '%s and %s' % (arr[0], arr[1])
	return '%s, %s and %s' % (', '.join(arr[:-2]), arr[-2], arr[-1])


def format_duration(seconds):
	if seconds < 1:
		return 'now'
	print(seconds)
	arr = []
	years = days = hours = minutes = secs = 0
	minutes, secs = divmod(seconds, 60)
	hours, minutes = divmod(minutes, 60)
	days, hours = divmod(hours, 24)
	years, days = divmod(days, 365)
	add_plurar(arr, years, 'year')
	add_plurar(arr, days, 'day')
	add_plurar(arr, hours, 'hour')
	add_plurar(arr, minutes, 'minute')
	add_plurar(arr, secs, 'second')
	return format_output_arr(arr)

test.assert_equals(format_duration(1), "1 second")
test.assert_equals(format_duration(62), "1 minute and 2 seconds")
test.assert_equals(format_duration(120), "2 minutes")
test.assert_equals(format_duration(3600), "1 hour")
test.assert_equals(format_duration(3662), "1 hour, 1 minute and 2 seconds")
