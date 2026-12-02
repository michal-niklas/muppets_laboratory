def valid_ISBN10(isbn):
	if len(isbn) != 10:
		return False
	s = 0
	try:
		for i, c in enumerate(isbn, start=1):
			if i == 10 and c in 'xX':
				cn = 10
			else:
				cn = int(c)
			s += cn * i
	except ValueError:
		return False
	return s % 11 == 0


import codewars_test as test

@test.describe("Sample tests")
def tests():
    @test.it("Some examples")
    def tests():
        test.assert_equals(valid_ISBN10('1112223339'), True)
        test.assert_equals(valid_ISBN10('048665088X'), True)
        test.assert_equals(valid_ISBN10('1293000000'), True)
        test.assert_equals(valid_ISBN10('1234554321'), True)
        test.assert_equals(valid_ISBN10('1234512345'), False)
        test.assert_equals(valid_ISBN10('1293'), False)
        test.assert_equals(valid_ISBN10('X123456788'), False)
        test.assert_equals(valid_ISBN10('ABCDEFGHIJ'), False)
        test.assert_equals(valid_ISBN10('XXXXXXXXXX'), False)
        test.assert_equals(valid_ISBN10('123456789T'), False)
