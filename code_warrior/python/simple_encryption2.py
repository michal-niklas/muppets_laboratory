import Test

ALLOWED_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.,:;-?! '()$%&\""
ALLOWED_CHARS_LEN = len(ALLOWED_CHARS)


def check_input(text):
	for ch in text:
		if ch not in ALLOWED_CHARS:
			raise Exception('char not allowed')


def chr_idx(ch):
	return ALLOWED_CHARS.find(ch)


def get_chr(idx):
	while idx >= ALLOWED_CHARS_LEN:
		idx -= ALLOWED_CHARS_LEN
	return ALLOWED_CHARS[idx]


def switch_case(ch):
	if ch == ch.upper():
		return ch.lower()
	if ch == ch.lower():
		return ch.upper()
	return ch


def decrypt(encrypted_text):
	if not encrypted_text:
		return encrypted_text
	check_input(encrypted_text)
	result = []
	for idx, ch in enumerate(encrypted_text):
		if idx == 0:
			ch = get_chr(-chr_idx(ch) - 1)
			last_ch = ch
		else:
			new_idx = ALLOWED_CHARS_LEN - chr_idx(ch) + chr_idx(last_ch)
			ch = get_chr(new_idx)
			last_ch = ch
		if idx % 2 != 0:
			ch = switch_case(ch)
		result.append(ch)
	return ''.join(result)


def encrypt(text):
	if not text:
		return text
	check_input(text)
	result = []
	for idx, ch in enumerate(text):
		if idx == 0:
			last_ch = ch
			ch = get_chr(-chr_idx(ch) - 1)
		else:
			if idx % 2 != 0:
				ch = switch_case(ch)
			new_idx = chr_idx(last_ch) - chr_idx(ch)
			last_ch = ch
			ch = get_chr(new_idx)
		result.append(ch)
	return ''.join(result)


Test.describe('Basic Encrypt Tests')

Test.assert_equals(encrypt("Business"), "&61kujla")
Test.assert_equals(decrypt("&61kujla"), "Business")

Test.assert_equals(encrypt("Do the kata \"Kobayashi-Maru-Test!\" Endless fun and excitement when finding a solution!"), "$-Wy,dM79H'i'o$n0C&I.ZTcMJw5vPlZc Hn!krhlaa:khV mkL;gvtP-S7Rt1Vp2RV:wV9VuhO Iz3dqb.U0w")
Test.assert_equals(encrypt("This is a test!"), "5MyQa9p0riYplZc")
Test.assert_equals(encrypt("This kata is very interesting!"), "5MyQa79H'ijQaw!Ns6jVtpmnlZ.V6p")

Test.describe('Basic Decrypt Tests')
Test.assert_equals(decrypt("$-Wy,dM79H'i'o$n0C&I.ZTcMJw5vPlZc Hn!krhlaa:khV mkL;gvtP-S7Rt1Vp2RV:wV9VuhO Iz3dqb.U0w"), "Do the kata \"Kobayashi-Maru-Test!\" Endless fun and excitement when finding a solution!")
Test.assert_equals(decrypt("5MyQa9p0riYplZc"), "This is a test!")
Test.assert_equals(decrypt("5MyQa79H'ijQaw!Ns6jVtpmnlZ.V6p"), "This kata is very interesting!")

Test.describe('None or Empty')
Test.assert_equals(encrypt(""), "")
Test.assert_equals(decrypt(""), "")
Test.assert_equals(encrypt(None), None)
Test.assert_equals(decrypt(None), None)

Test.describe('Not Allowed Chars')
Test.expect_error("Not allowed chars should lead to an Error", lambda: encrypt("A5#"))
Test.expect_error("Not allowed chars should lead to an Error", lambda: decrypt("A5#"))
