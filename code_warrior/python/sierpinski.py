import nose.tools as test

def double_lines(lines):
	new_lines = []
	ll = len(lines[-1])
	for line in lines:
		nl = '%*s' % (ll, line)
		new_lines.append(nl + nl)
	lines.extend(new_lines)


def sierpinski(n):
	"""Returns a string containing the nth iteration of the Sierpinski Gasket fractal"""
	lines = ['L ', ]
	for i in range(n):
		double_lines(lines)
	return '\n'.join([s.strip() for s in lines]).strip()


def main():
	for i in range(5):
		print('poziom %d:\n%s\n\n\n' % (i, sierpinski(i)))
	#return
	
	level0 = 'L'
	test.assert_equals(sierpinski(0), level0, "sierpinski(0)")
	level1 = '''
L
L L
	'''.strip()
	test.assert_equals(sierpinski(1), level1, "sierpinski(1)")
	level2 = '''
L
L L
L   L
L L L L
	'''.strip()
	test.assert_equals(sierpinski(2), level2, "sierpinski(2)")
	level3 = '''
L
L L
L   L
L L L L
L       L
L L     L L
L   L   L   L
L L L L L L L L
	'''.strip()
	test.assert_equals(sierpinski(3), level3, "sierpinski(3)")

main()
