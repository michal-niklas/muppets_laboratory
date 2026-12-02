import Test as test

def Dragon(n):
	try:
		if n < 0:
			return ''
		s = 'Fa'
		for i in range(n):
			r = []
			for l in s:
				if l == 'a':
					r.append('aRbFR')
				elif l == 'b':
					r.append('LFaLb')
				else:
					r.append(l)
			s = ''.join(r)
		s = s.replace('a', '')
		s = s.replace('b', '')
		return s
	except:
		return ''
  
test.assert_equals(Dragon(0), 'F')
test.assert_equals(Dragon(1), 'FRFR')
test.assert_equals(Dragon(2), 'FRFRRLFLFR')
