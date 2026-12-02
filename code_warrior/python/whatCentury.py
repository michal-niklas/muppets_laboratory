def whatCentury(year):
	if year.endswith('00'):
		w = int(year[:2])
	else:
		w = int(year[:2]) + 1
	ws = str(w)
	pf = 'th'
	if w > 20:
		if ws.endswith('1'):
			pf = 'st'
		elif ws.endswith('2'):
			pf = 'nd'
		elif ws.endswith('3'):
			pf = 'rd'
	return ws + pf


def test(y, c):
	c2 = whatCentury(y)
	if c == c2:
		r = 'ok'
	else:
		r = 'ERROR, result=%s != %s' % (c2, c)
	print('%s: %s, %s' % (y, c2, r))


def main():
	test('1999', '20th')
	test('2011', '21st')
	test('2154', '22nd')
	test('2259', '23rd')
	test('1124', '12th')
	test('2000', '20th')

main()
