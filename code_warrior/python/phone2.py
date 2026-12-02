import Test

import re

drx = ("/+1-541-754-3010 156 Alphand St. <J Steeve>\n 133, Green, Rd. <E Kustur> NY-56423 ;+1-541-914-3010;\n"
"+1-541-984-3012 <P Reed> /PO Box 530; Pollocksville, NC-28573\n :+1-321-512-2222 <Paul Dive> Sequoia Alley PQ-67209\n"
"+1-741-984-3090 <Peter Reedgrave> _Chicago\n :+1-921-333-2222 <Anna Stevens> Haramburu_Street AA-67209\n"
"+1-111-544-8973 <Peter Pan> LA\n +1-921-512-2222 <Wilfrid Stevens> Wild Street AA-67209\n"
"<Peter Gone> LA ?+1-121-544-8974 \n <R Steell> Quora Street AB-47209 +1-481-512-2222!\n"
"<Arthur Clarke> San Antonio $+1-121-504-8974 TT-45120\n <Ray Chandler> Teliman Pk. !+1-681-512-2222! AB-47209,\n"
"<Sophia Loren> +1-421-674-8974 Bern TP-46017\n <Peter O'Brien> High Street +1-908-512-2222; CC-47209\n"
"<Anastasia> +48-421-674-8974 Via Quirinal Roma\n <P Salinger> Main Street, +1-098-512-2222, Denver\n"
"<C Powel> *+19-421-674-8974 Chateau des Fosses Strasbourg F-68000\n <Bernard Deltheil> +1-498-512-2222; Mount Av.  Eldorado\n"
"+1-099-500-8000 <Peter Crush> Labrador Bd.\n +1-931-512-4855 <William Saurin> Bison Street CQ-23071\n"
"<P Salinge> Main Street, +1-098-512-2222, Denve\n")

RE_PHONE = re.compile(r'(\S*)(\+\d+-\d\d\d-\d\d\d-\d\d\d\d)(\S*)')
RE_NAME = re.compile(r'(\S*)(<.*>)(\S*)')


def parse_line(line0, phone_dict):
	line = line0
	phone = name = address = ''

	rx_name = RE_NAME.search(line)
	if rx_name:
		name = rx_name.group(2)
		line = line[0:rx_name.start(1)] + ' ' + line[rx_name.end(3):]
		name = name[1:-1]

	rx_phone = RE_PHONE.search(line)
	if not rx_phone:
		return
	phone = rx_phone.group(2)
	line = line[0:rx_phone.start(1)] + ' ' + line[rx_phone.end(3):]
	phone = phone.strip('+')

	address = line.strip()
	for c in '_/,;':
		address = address.replace(c, ' ')
	while '  ' in address:
		address = address.replace('  ', ' ')
	address = address.strip()

	if 0:
		print('line [%s]' % line0)
		print('phone [%s]' % phone)
		print('name [%s]' % name)
		print('address [%s]' % address)
		print('-----')
	try:
		phone_dict[phone].append((phone, name, address))
	except KeyError:
		phone_dict[phone] = [(phone, name, address), ]
	return phone, name, address


def parse_phones(strng):
	phone_dict = {}
	for line in strng.split('\n'):
		parse_line(line, phone_dict)
	return phone_dict


def phone(strng, num):
	phone_dict = parse_phones(strng)
	try:
		arr = phone_dict[num]
		if len(arr) > 1:
			return 'Error => Too many people: %s' % (num)
		phone, name, address = arr[0]
		return "Phone => %s, Name => %s, Address => %s" % (phone, name, address)
	except KeyError:
		return 'Error => Not found: %s' % (num)


def testing(actual, expected):
	Test.assert_equals(actual, expected)


Test.describe("phone")
Test.it("Basic tests")
testing(phone(drx, "48-421-674-8974"), "Phone => 48-421-674-8974, Name => Anastasia, Address => Via Quirinal Roma")
testing(phone(drx, "1-921-512-2222"), "Phone => 1-921-512-2222, Name => Wilfrid Stevens, Address => Wild Street AA-67209")
testing(phone(drx, "1-908-512-2222"), "Phone => 1-908-512-2222, Name => Peter O'Brien, Address => High Street CC-47209")
testing(phone(drx, "1-541-754-3010"), "Phone => 1-541-754-3010, Name => J Steeve, Address => 156 Alphand St.")
testing(phone(drx, "1-121-504-8974"), "Phone => 1-121-504-8974, Name => Arthur Clarke, Address => San Antonio TT-45120")
testing(phone(drx, "1-498-512-2222"), "Phone => 1-498-512-2222, Name => Bernard Deltheil, Address => Mount Av. Eldorado")
testing(phone(drx, "1-098-512-2222"), "Error => Too many people: 1-098-512-2222")
testing(phone(drx, "5-555-555-5555"), "Error => Not found: 5-555-555-5555")
