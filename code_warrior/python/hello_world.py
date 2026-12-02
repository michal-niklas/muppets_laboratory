def hello_world():
	r = chr(72)
	for c in [101, 108, 108, 111, 44, 32, 87, 111, 114, 108, 100, 33]:
		r += chr(c)
	return r




import codewars_test as test

@test.describe("Tests")
def full():
    @test.it("Should work")
    def _():
        test.assert_equals(hello_world(), 'Hello, World!')


s = []
for c in "Hello, World!":
	print(ord(c))
