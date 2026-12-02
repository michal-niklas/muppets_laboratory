/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function reverseString(s) {
	return s.split("").reverse().join("");
}


function getStrCharDigit(s, idx) {
	if (idx < s.length) {
		return parseInt(s.charAt(idx));
	}
	return 0;
}


function sumStrings(a, b) {
	var ar = reverseString(a);
	var br = reverseString(b);
	var rr = [];
	var rest = 0;
	var sum = 0;
	for (var i = 0; i < Math.max(ar.length, br.length); ++i) {
		sum = getStrCharDigit(ar, i) + getStrCharDigit(br, i) + rest;
		if (sum < 10) {
			rest = 0;
		}
		else {
			var s2 = sum % 10;
			rest = (sum - s2) / 10;
			sum = s2;
		}
		rr.push(sum);
	}
	if (rest > 0) {
		rr.push(rest);
	}
	rr = rr.reverse();
	return rr.join("").replace(/^0+/, "");
}


Test.assertEquals(sumStrings("123", "456"), "579");
Test.assertEquals(sumStrings("123", "1"), "124");
Test.assertEquals(sumStrings("99", "13"), "112");
Test.assertEquals(sumStrings("712569312664357328695151392", "8100824045303269669937"), "712577413488402631964821329");
Test.assertEquals(sumStrings('00103', '08567'), "8670");
