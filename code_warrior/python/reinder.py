import Test as test

def reindeer(presents):
	if presents < 1:
		return 2
	if presents > 6 * 30:
		raise Exception("Too many presents")
	rr, r = divmod(presents, 30)
	if r > 0:
		rr += 1
	return 2 + rr



test.describe('Santas Reindeers')
test.it('Should return the correct number of reindeers')
test.assert_equals(reindeer(0), 2, '0 presents')
test.assert_equals(reindeer(1), 3, '1 present')
test.assert_equals(reindeer(29), 3, '29 presents')
test.assert_equals(reindeer(30), 3, '30 presents')
test.assert_equals(reindeer(31), 4, '31 presents')
test.assert_equals(reindeer(32), 4, '32 presents')
test.assert_equals(reindeer(179), 8, '179 presents')
test.assert_equals(reindeer(180), 8, '180 presents')

test.it('Should throw an error')
try:
  reindeer(200)
  test.fail('Expected error for 200 presents')
except Exception:
  test.it('Threw an error!')
