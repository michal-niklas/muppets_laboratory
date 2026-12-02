import test

DANGEROUS_CHARS = {
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    '&': '&amp;',
}

def quote_char(c):
	try:
		return DANGEROUS_CHARS[c]
	except KeyError:
		return c

def html_special_chars(data):
	return ''.join([quote_char(c) for c in data])


test.assert_equals(html_special_chars("<h2>Hello World</h2>"), "&lt;h2&gt;Hello World&lt;/h2&gt;")
test.assert_equals(html_special_chars("Hello, how would you & I fare?"), "Hello, how would you &amp; I fare?")
test.assert_equals(html_special_chars('How was "The Matrix"?  Did you like it?'), 'How was &quot;The Matrix&quot;?  Did you like it?')
test.assert_equals(html_special_chars("<script>alert('Website Hacked!');</script>"), "&lt;script&gt;alert('Website Hacked!');&lt;/script&gt;")
