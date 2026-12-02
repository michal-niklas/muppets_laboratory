import Test


def find1(needle, haystack):
	print('Test.assert_equals(find("%s", "%s"), xx)    # [%s] [%s]' % (needle, haystack, type(needle).__name__, type(haystack).__name__))
	needle = str(needle)
	haystack = str(haystack)
	if needle == haystack:
		return 0
	ln = len(needle)
	if len(haystack) < ln:
		return -1
	for i in range(len(haystack) - len(needle) + 1):
		if str_matches(needle, haystack[i:i + ln]):
			return i
	return -1



def str_matches(needle, s):
	for i in range(len(needle)):
		if needle[i] != '_' and needle[i] != s[i]:
			return 0
	return 1


def find(needle, haystack):
	needle = str(needle)
	haystack = str(haystack)
	ln = len(needle)
	if len(haystack) < ln:
		return -1
	for i in range(len(haystack) - len(needle) + 1):
		if str_matches(needle, haystack[i:i + ln]):
			return i
	return -1


def test():
	haystack = "Once upon a midnight dreary, while I pondered, weak and weary"

	Test.describe("RegEx Tests")
	Test.it("Normal Search Test")
	Test.assert_equals(find("Once", haystack), 0)
	Test.assert_equals(find("midnight", haystack), 12)
	Test.assert_equals(find("codewars", haystack), -1)

	Test.it("Wild Search Test")
	Test.assert_equals(find("_po_", haystack), 5)
	Test.assert_equals(find("___night", haystack), 12)
	Test.assert_equals(find("O_c", haystack), 0)
	Test.assert_equals(find(None, None), 0)

	Test.assert_equals(find('--_.', '-..,.44$&%$--,.,'), 11)
	Test.assert_equals(find("--_.,", "-..,.44$&%$--,.,"), 11)


test()
