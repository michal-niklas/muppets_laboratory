import Test


def domain_name(url):
	print('url: [%s]' % (url))
	if not url:
		return url
	result = url
	if '://' in result:
		_, result = result.split('://', 1)
	if '/' in result:
		result, _ = result.split('/', 1)
	if '.' in result:
		arr = result.split('.')
		if len(arr) > 1 and arr[0].lower() == 'www':
			return arr[1]
		return arr[0]
	return result


Test.assert_equals(domain_name("http://github.com/carbonfive/raygun"), "github")
Test.assert_equals(domain_name("http://www.zombie-bites.com"), "zombie-bites")
Test.assert_equals(domain_name("https://www.cnet.com"), "cnet")
Test.assert_equals(domain_name("www.xakep.ru"), "xakep")
