import Test

def is_valid_IP(strng):
	try:
		arr = strng.split('.')
		if len(arr) != 4:
			return False
		for ps in arr:
			p = int(ps)
			if p < 0 or p > 255:
				return False
			if str(p) != ps:
				return False
		return True
	except:
		return False

Test.assert_equals(is_valid_IP('12.255.56.1'),     True)
Test.assert_equals(is_valid_IP(''),                False)
Test.assert_equals(is_valid_IP('abc.def.ghi.jkl'), False)
Test.assert_equals(is_valid_IP('123.456.789.0'),   False)
Test.assert_equals(is_valid_IP('12.34.56'),        False)
Test.assert_equals(is_valid_IP('12.34.56 .1'),     False)
Test.assert_equals(is_valid_IP('12.34.56.-1'),     False)
Test.assert_equals(is_valid_IP('123.045.067.089'), False)
