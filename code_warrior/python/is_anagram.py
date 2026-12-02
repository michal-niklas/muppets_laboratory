def get_lletters(txt):
	r = {}
	for c in txt:
		c = c.lower()
		try:
			r[c] += 1
		except KeyError:
			r[c] = 1
	return r

def is_anagram(test, original):
	return get_lletters(test) == get_lletters(original)


import codewars_test as test


@test.describe("Fixed Tests")
def fixed_tests():
    @test.it('Basic Test Cases')
    def basic_test_cases():
        test.assert_equals(is_anagram("foefet", "toffee"), True, 'The word foefet is an anagram of toffee')
        test.assert_equals(is_anagram("Buckethead", "DeathCubeK"), True, 'The word Buckethead is an anagram of DeathCubeK')
        test.assert_equals(is_anagram("Twoo", "WooT"), True, 'The word Twoo is an anagram of WooT')
        test.assert_equals(is_anagram("dumble", "bumble"), False, 'Characters do not match for test case dumble, bumble')
        test.assert_equals(is_anagram("ound", "round"), False, 'Missing characters for test case ound, round')
        test.assert_equals(is_anagram("apple", "pale"), False, 'Same letters, but different count')
