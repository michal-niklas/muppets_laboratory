for s in (1, 2, 3):
	for w in range(10, 15):
		for v in range(10, 30):
			r = (0.39 * w / s) + (11.8 * v / w)
			if '%.02f' % r == '23.36':
				print(s, w, v)
