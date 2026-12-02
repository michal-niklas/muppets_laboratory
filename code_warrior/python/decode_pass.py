import test

def decode_bits(bits):
	n = int(bits, 2)
	return chr(n)


def decode_pass(pass_list, bits):
	bits_pass = ''.join([decode_bits(s) for s in bits.split(' ')])
	for s in pass_list:
		if s == bits_pass:
			return s
	return False


test.assert_equals(decode_pass(['password123', 'admin', 'admin1'], '01110000 01100001 01110011 01110011 01110111 01101111 01110010 01100100 00110001 00110010 00110011'), 'password123');
test.assert_equals(decode_pass(['password321', 'admin', 'admin1'], '01110000 01100001 01110011 01110011 01110111 01101111 01110010 01100100 00110001 00110010 00110011'), False);
test.assert_equals(decode_pass(['password456', 'pass1', 'test12'], '01110000 01100001 01110011 01110011 01110111 01101111 01110010 01100100 00110001 00110010 00110011'), False);
