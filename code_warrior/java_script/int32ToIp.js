/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function int32ToIp1(int32){
	var v = ("00000000" + int32.toString(16)).slice(-8);
	var r = "";
	var i = 0;
	while (i < v.length) {
		if (r.length > 0) {
			r += ".";
		}
		var part = v.slice(i, i + 2);
		i += 2;
		r = r + parseInt(part, 16).toString();
	}
	return r;
}



function int32ToIp(int32){
	var a = [];
	for (var i = 0; i < 4; ++i) {
		a.push((int32 >>> (8 * i) & 0x00FF).toString());
	}
	return a.reverse().join('.');
}



Test.assertEquals(int32ToIp(2149583361), "128.32.10.1");
Test.assertEquals(int32ToIp(0), "0.0.0.0");
