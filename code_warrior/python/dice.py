import Test as test

def dice(minimum, maximum):
	import random
	return random.randint(minimum, maximum)

# Write your own test cases with text.expect( bool )!
for i in range(100):
	test.expect(dice(0, i) in range(i + 1))
