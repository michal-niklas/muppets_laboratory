/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function narcissistic(value) {
	var vs = "" + value;
	if (vs.length === 1) {
		return true;
	}
	var r = 0;
	for (var i = 0; i < vs.length; ++i) {
		var n = parseInt(vs.charAt(i));
		r += Math.pow(n, vs.length);
	}
	return r === value;
}


Test.expect(narcissistic(7), "7 is narcissistic");
Test.expect(narcissistic(371), "371 is narcissistic");
