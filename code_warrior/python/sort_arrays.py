def sort_me(courses):
	def keyfun(itm):
		v1, v2 = itm.split('-')
		return v2, v1
	return sorted(courses, key=keyfun)


import Test as test

def test_case():
	test.assert_equals(sort_me(['aeb-1305', 'site-1305', 'play-1215', 'web-1304', 'site-1304', 'beb-1305']), ["play-1215", "site-1304", "web-1304", "aeb-1305", "beb-1305", "site-1305"])

test_case()
