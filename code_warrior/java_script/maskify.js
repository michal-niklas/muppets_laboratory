/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

// return masked string
function maskify(cc) {
	var p1 = "";
	for (var i = 0; i < cc.length - 4; ++i) {
		p1 += "#";
	}
	var p2 = cc.slice(-4);
	return p1 + p2;
}


Test.assertEquals(maskify('4556364607935616'), '############5616');
Test.assertEquals(maskify('1'), '1');
Test.assertEquals(maskify('11111'), '#1111');
