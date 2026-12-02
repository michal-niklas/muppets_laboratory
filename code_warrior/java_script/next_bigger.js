/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function nextBigger(n) {
	var digits = n.toString().split("");
	var p = -1;
	for (var i = digits.length; i > 0; --i) {
		if (digits[i - 1] < digits[i]) {
			var tmp = digits[i - 1];
			var t2idx = i;
			for (var j = i + 1; j < digits.length; ++j) {
				if (digits[j] > tmp && digits[j] < digits[t2idx]) {
					t2idx = j;
				}
			}
			digits[i - 1] = digits[t2idx];
			digits[t2idx] = tmp;
			p = i;
			break;
		}
	}
	if (p >= 0) {
		var p1 = digits.slice(0, p).join("");
		var p2 = digits.slice(p).sort().join("");
		return parseInt(p1 + p2);
	}
	return -1;
}


Test.assertEquals(nextBigger(9), -1);
Test.assertEquals(nextBigger(111), -1);
Test.assertEquals(nextBigger(531), -1);


Test.assertEquals(nextBigger(12), 21);
Test.assertEquals(nextBigger(513), 531);
Test.assertEquals(nextBigger(2017), 2071);
Test.assertEquals(nextBigger(414), 441);
Test.assertEquals(nextBigger(144), 414);

Test.assertEquals(nextBigger(1234567890), 1234567908);
Test.assertEquals(nextBigger(459853), 483559);
