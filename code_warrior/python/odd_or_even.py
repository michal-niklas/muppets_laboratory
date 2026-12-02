import codewars_test as test

"""
int odd_or_even(unsigned n)
{
  if (n % 2 != 0)
    return EITHER;
  if (n / 2 % 2 == 0)
    return EVEN; 
  return ODD;
}
"""

def odd_or_even(n):
	if n % 2 != 0:
		return "Either"
	m = n / 2
	if m % 2 == 0:
		return "Even"
	return "Odd"


@test.describe("Example")
def test_group():
    @test.it("Basic Test")
    def test_case():
        test.assert_equals(odd_or_even(1), "Either")
        test.assert_equals(odd_or_even(3), "Either")
        test.assert_equals(odd_or_even(6), "Odd")
        test.assert_equals(odd_or_even(8), "Even")
