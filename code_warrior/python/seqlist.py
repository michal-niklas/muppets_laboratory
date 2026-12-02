import Test as test

def seqlist(first, c, l):
	result = []
	n = first
	while len(result) < l:
		result.append(n)
		n += c
	return result


test.assert_equals(seqlist(0,1,20),[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19])    
