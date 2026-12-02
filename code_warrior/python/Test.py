def describe(title):
	print('\n == %s ==' % (title))

def it(title):
	print('\n%s' % (title))

def expect(cnd, err_msg=None):
	if cnd:
		print('ok')
	else:
		if not err_msg:
			err_msg = 'Something is terribly wrong'
		print(err_msg)


def assert_equals(a, b, err_msg=None):
	r = a == b
	if r:
		print('ok: [%s]' % (str(a)))
	else:
		s_err = 'ERROR:\n     got [%s]\nexpected [%s]\n\n' % (str(a), str(b))
		if err_msg:
			s_err += '; ' + err_msg
		print(s_err)
	return r


def assert_approx_equals(a, b, err_msg=None):
	r = abs(a - b) < 0.0001
	if r:
		print('ok: [%s]' % (str(a)))
	else:
		s_err = 'ERROR:\n     got [%s]\nexpected [%s]\n\n' % (str(a), str(b))
		if err_msg:
			s_err += '; ' + err_msg
		print(s_err)
	return r


# Test.expect_error("It should give an error for invalid input",lambda: luck_check('6F43E8'))
def expect_error(msg, f):
	try:
		r = f()
		print('No exception where function should raise exception!\nresult=[%s]' % (r))
		print(msg)
	except:
		print('ok, function raises exception as expected')


def assert_linked_list_equals(listA, listB, txt):
	if listA == listB:
		return 1
	ha = listA
	hb = listB
	while ha is not None:
		if not assert_equals(ha.data, hb.data):
			return
		ha = ha.next
		hb = hb.next
	assert_equals(ha, hb)
