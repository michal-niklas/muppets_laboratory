def narcissistic(value):
	vs = str(value)
	v2 = 0
	kp = len(vs)
	for ns in vs:
		v2 += int(ns) ** kp
	return value == v2


import codewars_test as test

@test.describe("Examples")
def examples():

    @test.it("Narcissistic numbers")
    def narcissistic_tests():
        test.assert_equals(narcissistic(153), True, '153 is narcissistic');
        #test.assert_equals(narcissistic(7), True, '7 is narcissistic');
        #test.assert_equals(narcissistic(371), True, '371 is narcissistic');

    @test.it("Not narcissistic numbers")
    def not_narcissistic_tests():
        #test.assert_equals(narcissistic(122), False, '122 is not narcissistic')
        pass