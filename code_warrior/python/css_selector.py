import Test


import re


def weight_hash(s):
	return s.count('#')


def weight_class(s):
	return s.count('.')

RE_ELEMENTS_SPLIT = re.compile(r'[ \.]')


def weight_more_elements(s):
	a = [e for e in RE_ELEMENTS_SPLIT.split(s) if len(e) > 0]
	return len(a)


def weight_star(s):
	if '*' in s:
		return 0
	return 1


def cmp_weight(a, b, weight_fun):
	aw = weight_fun(a)
	bw = weight_fun(b)
	if aw == bw:
		return None
	if aw > bw:
		return a
	return b


def compare(a, b):
	for fun in [weight_hash, weight_class, weight_more_elements, weight_star]:
		r = cmp_weight(a, b, fun)
		if r is not None:
			break
	if r is None:
		r = b
	return r


Test.describe("Do some testing")
Test.assert_equals(compare("body p", "div"), "body p")
Test.assert_equals(compare(".class", "#id"), "#id")
Test.assert_equals(compare("div.big", ".small"), "div.big")
Test.assert_equals(compare(".big", ".small"), ".small")
