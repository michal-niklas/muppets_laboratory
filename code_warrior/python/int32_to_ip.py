import Test as test

def int32_to_ip(int32):
	rb = []
	for i in range(3, -1, -1):
		rb.append(str((int32 >> (i * 8)) & 0x00FF))
	return '.'.join(rb)


test.assert_equals(int32_to_ip(2154959208), "128.114.17.104")
test.assert_equals(int32_to_ip(0), "0.0.0.0")
test.assert_equals(int32_to_ip(2149583361), "128.32.10.1")
