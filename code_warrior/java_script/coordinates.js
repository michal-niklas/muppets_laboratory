/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function parseFloatEx(sn) {
	var s = sn.trim();
	if (s.charAt(0) === "-") {
		s = s.substring(1);
	}
	var lastDot = -1;
	var ch = "";
	for (var i = 0; i < s.length; ++i) {
		ch = s.charAt(i);
		if (ch === ".") {
			if (lastDot < 0) {
				lastDot = i;
			}
			else {
				return NaN;
			}
		}
		else if ("0123456789".indexOf(ch) < 0) {
			return NaN;
		}
	}
	return parseFloat(sn);
}



function isValidCoordinates(coordinates){
	var arr = coordinates.split(",");
	if (arr.length !== 2) {
		return false;
	}
	try {
		var lat = parseFloatEx(arr[0]);
		if (lat >= -90 && lat <= 90) {
			var lon = parseFloatEx(arr[1]);
			if (lon >= -180 && lon <= 180) {
				return true;
			}
		}
	}
	catch (e) {
		console.log(e);
	}
	return false;
}


function test() {
	var i;

	var ValidCoordinates = [
		"-23, 25",
		"4, -3",
		"24.53525235, 23.45235",
		"04, -23.234235",
		"43.91343345, 143"
		];
	for(i in ValidCoordinates ) {
		Test.expect(isValidCoordinates(ValidCoordinates[i]), ValidCoordinates[i] + " validation failed.");
	}

	var InvalidCoordinates = [
		"23.234, - 23.4234",
		"2342.43536, 34.324236",
		"N23.43345, E32.6457",
		"99.234, 12.324",
		"6.325624, 43.34345.345",
		"0, 1,2",
		"0.342q0832, 1.2324",
		"23.245, 1e1"
		];
	for(i in InvalidCoordinates ) {
		Test.expect(!isValidCoordinates(InvalidCoordinates[i]), InvalidCoordinates[i] + " validation failed.");
	}
}

test();
