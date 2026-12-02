import Test

def encode_rail_fence_cipher(string, n):
	if not string:
		return string
	if n < 2:
		return string
	rails = []
	rail_no = 0
	direction = +1
	for c in string:
		try:
			rails[rail_no].append(c)
		except IndexError:
			rails.append([c, ])
		rail_no += direction
		if rail_no < 0:
			direction = +1
			rail_no = 1
		if rail_no >= n:
			direction = -1
			rail_no = n - 2
	result = ''
	for i in range(n):
		result += ''.join(rails[i])
	return result

def divide_str_by_len(s, l):
	result = []
	start = 0, stop = l
	while start < len(s):
		result.append(s[start:stop])
		start += l
		stop += l
	return result


def decode_rail_fence_cipher(string, n):
	if not string:
		return string
	if n < 2:
		return string
	result = ''
	cycle_len = n * 2 - 2
	base_puzzle_width = int(len(string) / cycle_len)
	parts = divide_str_by_len(string, n)
	for
	return result


Test.assert_equals(encode_rail_fence_cipher("WEAREDISCOVEREDFLEEATONCE", 3), "WECRLTEERDSOEEFEAOCAIVDEN");
Test.assert_equals(encode_rail_fence_cipher("Hello, World!", 3), "Hoo!el,Wrdl l");
Test.assert_equals(encode_rail_fence_cipher("Hello, World!", 4), "H !e,Wdloollr");
Test.assert_equals(encode_rail_fence_cipher("", 3), "");

if 0:
	Test.assert_equals(decode_rail_fence_cipher("H !e,Wdloollr", 4), "Hello, World!");
	Test.assert_equals(decode_rail_fence_cipher("WECRLTEERDSOEEFEAOCAIVDEN", 3), "WEAREDISCOVEREDFLEEATONCE");
	Test.assert_equals(decode_rail_fence_cipher("", 3), "");
