/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function hexStrToInt(hexStr) {
	return parseInt(hexStr, 16);
}


function hexStringToRGB(hexString) {
	var rv = hexStrToInt(hexString.charAt(1) + hexString.charAt(2));
	var gv = hexStrToInt(hexString.charAt(3) + hexString.charAt(4));
	var bv = hexStrToInt(hexString.charAt(5) + hexString.charAt(6));
	return {r: rv, g: gv, b: bv};
}


Test.assertSimilar(hexStringToRGB("#FF9933"), {r:255, g:153, b:51});
