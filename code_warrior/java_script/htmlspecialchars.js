var Test = require("code_warrior_test.js")

function escapeChar(ch) {
	switch (ch) {
		case '<': return '&lt;';
		case '>': return '&gt;';
		case '"': return '&quot;';
		case '&': return '&amp;';
		default: return ch;
	}
}

function htmlspecialchars(formData) {
	var result = []
	for (var i = 0; i < formData.length; ++i) {
		result.push(escapeChar(formData.charAt(i)));
	}
	return result.join("");
}

Test.assertEquals(htmlspecialchars("<h2>Hello World</h2>"), "&lt;h2&gt;Hello World&lt;/h2&gt;");
Test.assertEquals(htmlspecialchars("Hello, how would you & I fare?"), "Hello, how would you &amp; I fare?");
Test.assertEquals(htmlspecialchars('How was "The Matrix"?  Did you like it?'), 'How was &quot;The Matrix&quot;?  Did you like it?');
Test.assertEquals(htmlspecialchars("<script>alert('Website Hacked!');</script>"), "&lt;script&gt;alert('Website Hacked!');&lt;/script&gt;");
