/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

// return the missing number!
function findNumber(array) {
	for (var i = 1; i < array.length + 1; ++i) {
		if (array.indexOf(i) < 0) {
			return i;
		}
	}
	return array.length + 1;
}


Test.assertSimilar(findNumber([1, 3]), 2);
Test.assertSimilar(findNumber([2, 3, 4]), 1);
Test.assertSimilar(findNumber( [13, 11, 10, 3, 2, 1, 4, 5, 6, 9, 7, 8]), 12);
