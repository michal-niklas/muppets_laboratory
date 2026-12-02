def strip_comments(strng, markers):
	for marker in markers:
		p = strng.find(marker)
		while p >= 0:
			p2 = strng.find('\n', p)
			while p > 0 and strng[p - 1] in ' \r\t':
				p -= 1
			if p2 > 0:
				strng = strng[:p] + strng[p2:]
			else:
				strng = strng[:p]
			p = strng.find(marker, p)
	return strng


import codewars_test as test

solution = strip_comments

@test.describe('Test case')
def test_group():
	@test.it('Example')
	def test_case():
		test.assert_equals(solution('apples, pears # and bananas\ngrapes\nbananas !apples', ['#', '!']), 'apples, pears\ngrapes\nbananas')
		test.assert_equals(solution('a #b\nc\nd $e f g', ['#', '$']), 'a\nc\nd')
		test.assert_equals(solution(' a #b\nc\nd $e f g', ['#', '$']), ' a\nc\nd')
		test.assert_equals(solution('#g', ['#', '$']), '')
		test.assert_equals(solution('  #g', ['#', '$']), '')
		test.assert_equals(solution('#g\nala', ['#', '$']), '\nala')
