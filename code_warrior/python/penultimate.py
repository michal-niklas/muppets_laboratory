import Test as test

def penultimate(a):
	if a:
		if len(a) > 1:
			return a[-2]
		return a[0]
	return a


test.assert_equals(penultimate([1,2,3,4]), 3) # => 3
test.assert_equals(penultimate("Python is dynamic"), 'i') # => 'i'   
