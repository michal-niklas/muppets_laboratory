/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function validate(n) {
	var ns = n.toString();
	var sum = 0;
	var start = ns.length % 2;
	for (var i = 0; i < ns.length; ++i) {
		var nn = parseInt(ns.charAt(i));
		if (i == start) {
			nn *= 2;
			if (nn > 9) {
				nn -= 9;
			}
			start += 2;
		}
		sum += nn;
	}
	return (sum % 10 == 0);
}


Test.assertEquals(validate("123"), false);
Test.assertEquals(validate("891"), false);
Test.assertEquals(validate("924803"), true);


Test.assertEquals(validate("5364870280185666"), true);
Test.assertEquals(validate("4197071634043661"), true);
Test.assertEquals(validate("4203301334103867"), true);
