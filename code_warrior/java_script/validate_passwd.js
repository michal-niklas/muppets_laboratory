/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

var REGEXPS = [new RegExp("^[A-Za-z0-9]{6,}$"), new RegExp("[a-z]+"), new RegExp("[A-Z]+"), new RegExp("[0-9]+")];

function validate(password) {
	for (var i = 0; i < REGEXPS.length; ++i) {
		if (!REGEXPS[i].test(password)) {
			return false;
		}
	}
	return true;
}

Test.expect(validate("djI38D55"), "djI38D55 - Expected true");
Test.expect(!validate("a2.d412"), "a2.d412 - Expected false");
Test.expect(!validate("JHD5FJ53"), "JHD5FJ53 - Expected false");
Test.expect(!validate("!fdjn345"), "!fdjn345 - Expected false");
Test.expect(!validate("jfkdfj3j"), "jfkdfj3j - Expected false");
Test.expect(!validate("123"), "123 - Expected false");
Test.expect(!validate("abc"), "abc - Expected false");
Test.expect(validate("Password123"), "Password123 - Expected true");
Test.expect(!validate("DHSJdhjsU"), "DHSJdhjsU - Expected false");
