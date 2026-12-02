import Test as test

def avg(arr):
	return float(sum(arr)) / len(arr)

def cube_times(times):
	ts = sorted(times)
	t1 = float('%.2f' % (avg(ts[1:-1])))
	t2 = min(times)
	return (t1, t2)

print('zzz')
test.assert_equals(cube_times([9.5, 7.6, 11.4, 10.5, 8.1]), (9.37, 7.6))
test.assert_equals(cube_times([13.4, 12.3, 9.5, 11.9, 20.8]), (12.53, 9.5))
test.assert_equals(cube_times([28.3, 14.5, 17.3, 8.9, 10.1]), (13.97, 8.9))
