import Test as test

def find_even_index(arr):
	for i in range(len(arr)):
		j = len(arr) - 1
		sumj = 0
		while j > i:
			sumj += arr[j]
			if sumj == i:
				return i
			j -= 1
	return -1

test.assert_equals(find_even_index([1,2,3,4,3,2,1]),3)
test.assert_equals(find_even_index([1,100,50,-51,1,1]),1,)
test.assert_equals(find_even_index([1,2,3,4,5,6]),-1)
test.assert_equals(find_even_index([20,10,30,10,10,15,35]),3)
test.assert_equals(find_even_index([20,10,-80,10,10,15,35]),0)
test.assert_equals(find_even_index([10,-80,10,10,15,35,20]),6)
test.assert_equals(find_even_index(list(range(1,100))),-1)
test.assert_equals(find_even_index([0,0,0,0,0]),0,"Should pick the first index if more cases are valid")
test.assert_equals(find_even_index([-1,-2,-3,-4,-3,-2,-1]),3)
test.assert_equals(find_even_index(list(range(-100,-1))),-1)
