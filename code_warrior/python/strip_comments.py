def strip_comment_from_line(line0, markers):
	line = line0
	for marker in markers:
		p = line.find(marker)
		if p >= 0:
			line = line[:p].rstrip()
	return line


def strip_comments(strng, markers):
	lines = strng.split('\n')
	lines2 = []
	for line in lines:
		lines2.append(strip_comment_from_line(line, markers))
	return '\n'.join(lines2)


import codewars_test as test

solution = strip_comments

@test.describe('Test case')
def test_group():
	@test.it('Example')
	def test_case():
		test.assert_equals(solution('apples, pears # and bananas\ngrapes\nbananas !apples', ['#', '!']), 'apples, pears\ngrapes\nbananas')
		test.assert_equals(solution('a #b\nc\nd $e f g', ['#', '$']), 'a\nc\nd')
		test.assert_equals(solution(' a #b\nc\nd $e f g', ['#', '$']), ' a\nc\nd')
