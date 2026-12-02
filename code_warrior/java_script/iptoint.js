/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function s2bin(xs) {
	var r = "00000000" + parseInt(xs).toString(2);
	return r.substring(r.length - 8);
}

function ipToInt32(ip) {
	var arr = ip.split(".");
	var result = s2bin(arr[0]) + s2bin(arr[1]) + s2bin(arr[2]) + s2bin(arr[3]);
	return parseInt(result, 2);
}


Test.assertEquals(ipToInt32("128.32.10.1"), 2149583361, "wrong integer for ip: 128.32.10.1");
