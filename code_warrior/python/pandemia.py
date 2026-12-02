import Test as test

def infected(s):
	map2 = [c for c in s]
	infected = 0
	human_count = len(s)
	for i in range(len(map2)):
		c2 = map2[i]
		if c2 == '1':
			infected = 1
		if c2 == 'X':
			infected = 0
			human_count -= 1
		if infected:
			c2 = '1'
		map2[i] = c2
	i = len(map2)
	while i > 0:
		i -= 1
		c2 = map2[i]
		if c2 == '1':
			infected = 1
		if c2 == 'X':
			infected = 0
		if infected:
			c2 = '1'
		map2[i] = c2
	inf_cnt = map2.count('1')
	if human_count < 1:
		return 0
	return 100 * float(inf_cnt) / float(human_count)


fixeds = [
	("01000000X000X011X0X",73.33333333333333),
	("01X000X010X011XX", 72.72727272727273),
	("XXXXX", 0),
	("00000000X00X0000", 0),
	("0000000010", 100),
	("000001XXXX0010X1X00010", 100),
	("X00X000000X10X0100",42.857142857142854),
	]
for inp,exp in fixeds:
	test.assert_approx_equals(infected(inp),exp)
