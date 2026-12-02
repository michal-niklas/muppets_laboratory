/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

var largestDifference = function(data) {
	var r = 0;
	for (var i = 0; i < data.length; ++i) {
		for (var j = i + r + 1; j < data.length; ++j) {
			if (data[i] <= data[j]) {
				if (j - i > r) {
					r = j - i;
				}
			}
		}
	}
	return r;
};

Test.assertEquals(largestDifference([9, 4, 1, 10, 3, 4, 0, -1, -2]), 4); // data[1] <= data[5], so 5 - 1 = 4
Test.assertEquals(largestDifference([3, 2, 1]), 0); // never finds i<j such that data[i] <= data[j]
