import Test


def bin2gray(bits):
	bits2 = [bits[0], ]
	last_b = bits[0]
	for b in bits[1:]:
		if b != last_b:
			bits2 .append(1)
		else:
			bits2 .append(0)
		last_b = b
	return bits2


def gray2bin(bits):
	bits2 = [bits[0], ]
	last_g = bits[0]
	for b in bits[1:]:
		if b != last_g:
			bits2 .append(1)
			last_g = 1
		else:
			bits2 .append(0)
			last_g = 0
	return bits2


Test.describe("bin2gray:")

Test.it("should return gray code in an array")
Test.assert_equals(bin2gray([1, 0, 1]), [1, 1, 1])
Test.assert_equals(bin2gray([1, 1]), [1, 0])
Test.assert_equals(bin2gray([1, 1, 0, 0]), [1, 0, 1, 0])

Test.describe("gray2bin:")
Test.it("should return binary code in an array")
Test.assert_equals(gray2bin([1, 0]), [1, 1])
Test.assert_equals(gray2bin([1, 1, 1]), [1, 0, 1])
Test.assert_equals(gray2bin([1, 0, 1, 0]), [1, 1, 0, 0])

# 1010   11
