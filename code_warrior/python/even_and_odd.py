def even_and_odd(n):
	e = ['0', ]
	o = ['0', ]
	ns = str(n)
	for c in ns:
		if c in '13579':
			o.append(c)
		else:
			e.append(c)
	return int(''.join(e)), int(''.join(o))


import codewars_test as test

@test.describe("Example")
def test_group():
    @test.it("basic test cases")
    def test_case():
        test.assert_equals(even_and_odd(126453), (264, 153))
        test.assert_equals(even_and_odd(3012), (2, 31))
        test.assert_equals(even_and_odd(4628), (4628, 0))    
