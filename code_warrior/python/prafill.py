import Test

def prefill(n, v=None):
	try:
		nn = int(n)
	except Exception:
		raise TypeError('%s is invalid' % (n))
	if nn < 0:
		raise TypeError('%s is invalid' % (n))
	if nn == 0:
		return []
	return [v] * nn


def test():
	Test.assert_equals(prefill(3,1), [1,1,1])
	Test.assert_equals(prefill(2,'abc'), ['abc','abc'])
	Test.assert_equals(prefill('1',1), [1])
	Test.assert_equals(prefill(3, prefill(2,'2d')), [['2d','2d'],['2d','2d'],['2d','2d']])
	try: prefill('xyz', 1)
	except Exception as err: value=err
	Test.assert_equals(type(err), TypeError,"prefill did not throw the correct error")
	Test.assert_equals(str(err), "xyz is invalid","prefill did not throw the correct error")

test()
