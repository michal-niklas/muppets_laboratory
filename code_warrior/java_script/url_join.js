var Test = require("code_warrior_test.js")

function url_join(a1, a2) {
	if (a1.endsWith("/"))
		a1 = a1.substring(0, a1.length - 1)
	if (a2.startsWith("/"))
		a2 = a2.substring(1, a2.length)
	return a1 + "/" + a2;
}


function test_url_join(a1, a2, expected) {
	Test.assertSimilar(url_join(a1, a2), expected);
}

test_url_join("http://127.0.0.1:8765/isof/",  "speed1.xml", "http://127.0.0.1:8765/isof/speed1.xml")
test_url_join("http://127.0.0.1:8765/isof/", "/speed1.xml", "http://127.0.0.1:8765/isof/speed1.xml")

test_url_join("http://127.0.0.1:8765/isof",  "speed1.xml", "http://127.0.0.1:8765/isof/speed1.xml")
test_url_join("http://127.0.0.1:8765/isof", "/speed1.xml", "http://127.0.0.1:8765/isof/speed1.xml")
