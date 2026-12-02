/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function squareSum(numbers){
	var result = 0;
	for (var i = 0; i < numbers.length; ++i) {
		result += numbers[i] * numbers[i];
	}
	return result;
}

Test.assertSimilar(squareSum([1, 2, 2]), 9);
