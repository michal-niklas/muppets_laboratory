import Test as test

DIR = {'N': 'NORTH', 'S': 'SOUTH', 'W': 'WEST', 'E': 'EAST'}


def dirReduc(arr):
	arrs = []
	for a in arr:
		arrs.append(a[0])
	arrs = ''.join(arrs)
	while 1:
		a1 = arrs
		arrs = arrs.replace('NS', '')
		arrs = arrs.replace('SN', '')
		arrs = arrs.replace('EW', '')
		arrs = arrs.replace('WE', '')
		if a1 == arrs:
			break
	result = []
	for a in arrs:
		result.append(DIR[a])
	return result


a = ["NORTH", "SOUTH", "SOUTH", "EAST", "WEST", "NORTH", "WEST"]
test.assert_equals(dirReduc(a), ['WEST'])
u = ["NORTH", "WEST", "SOUTH", "EAST"]
test.assert_equals(dirReduc(u), ["NORTH", "WEST", "SOUTH", "EAST"])
