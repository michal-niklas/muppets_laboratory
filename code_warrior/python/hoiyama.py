# https://onlinetoolz.net/sequences#n=1%207%2024%2058%20115

def mountains_of_hoiyama(width):
	n = int((width + 1) / 2)
	return int((2 * pow(n, 3) - pow(n, 2) + n) / 2)

for i in range(10):
	print("%d -> %d" % (i, mountains_of_hoiyama(i)))


import codewars_test as test

@test.describe("Sample Tests.")
def tests():
    @test.it("Should return the weight of the mountain.")
    def test_mountains_of_hoiyama():
        test.assert_equals(mountains_of_hoiyama(1), 1)
        test.assert_equals(mountains_of_hoiyama(3), 7)
        test.assert_equals(mountains_of_hoiyama(5), 24)
        test.assert_equals(mountains_of_hoiyama(7), 58)
        test.assert_equals(mountains_of_hoiyama(9), 115)
        test.assert_equals(mountains_of_hoiyama(11), 201)
        test.assert_equals(mountains_of_hoiyama(13), 322)
        test.assert_equals(mountains_of_hoiyama(15), 484)
        test.assert_equals(mountains_of_hoiyama(17), 693)
        test.assert_equals(mountains_of_hoiyama(19), 955)
