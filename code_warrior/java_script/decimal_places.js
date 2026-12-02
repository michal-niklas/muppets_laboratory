/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function decimalPlaces_d(n) {
	var r = 0;
	console.log(n);
	//determine the number of decimal places in n
	try {
		var sn = n.toExponential();
		console.log(sn);
		var de = sn.indexOf("e");
		if (de > 0) {
			r = parseInt(sn.substring(de + 1));
			console.log("e:" + r);
			sn = sn.substring(0, de);
			console.log("sn:" + sn);
		}
		var di = sn.indexOf(".");
		if (di < 0) {
			if (r > 0) {
				r = 0;
			}
		} else {
			var sd = sn.length - di - 1;
			console.log("sd:" + sd);
			r = sd - r;
		}
	}
	catch (ex) {
	}
	if (r < 0) {
		r *= -1;
	}
	console.log("r:" + r);
	return r;
}


function decimalPlaces(n) {
	var r = 0;
	try {
		var sn = n.toExponential();
		var de = sn.indexOf("e");
		if (de > 0) {
			r = parseInt(sn.substring(de + 1));
			sn = sn.substring(0, de);
		}
		var di = sn.indexOf(".");
		if (di < 0) {
			if (r > 0) {
				r = 0;
			}
		} else {
			var sd = sn.length - di - 1;
			r = sd - r;
		}
	}
	catch (ex) {
	}
	if (r < 0) {
		r *= -1;
	}
	return r;
}



Test.assertEquals(decimalPlaces(3.14), 2);
Test.assertEquals(decimalPlaces(2.e-14), 14);
Test.assertEquals(decimalPlaces(-3.14e-21), 23);
Test.assertEquals(decimalPlaces(10.75), 2);
Test.assertEquals(decimalPlaces(NaN), 0);
Test.assertEquals(decimalPlaces(Infinity), 0);

Test.assertEquals(decimalPlaces(100), 0);
Test.assertEquals(decimalPlaces(-50), 0);
