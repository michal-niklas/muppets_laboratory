"""

"""

def round_int(n):
	r = int(n)
	return r


def secs_to_hms(s):
	h = m = 0
	if s > 59:
		m, s = divmod(s, 60)
	if m > 59:
		h, m = divmod(m, 60)
	return [h, m, s]


def race(v1, v2, g):
	#print('\n\n(%s,%s, %s)' % (v1, v2, g))
	if v1 >= v2:
		return None
	s = round_int(3600.0  * g / (v2 - v1))
	return secs_to_hms(s)


import codewars_test as test

@test.describe("race")
def tests():
    @test.it("basic tests")
    def basics():
        test.assert_equals(race(720, 850, 70), [0, 32, 18])
        test.assert_equals(race(80, 91, 37), [3, 21, 49])
        test.assert_equals(race(820, 81, 550), None)    
        test.assert_equals(race(720, 850, 37), [0, 17, 4])    
        test.assert_equals(race(81,812, 69), [0, 5, 39])
        test.assert_equals(race(181,282, 62), [0, 36, 49])
        test.assert_equals(race(315,371, 136), [2, 25, 42])
