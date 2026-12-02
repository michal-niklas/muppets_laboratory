/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

var lengthOfSequence = function (arr, n) {
	var start = -1;
	var stop = -1;
	var result = 0;
	for (var i in arr) {
		if (arr[i] == n) {
			if (stop > -1) {
				return 0;
			}
			if (start == -1) {
				start = i;
			} else {
				stop = i;
				++result;
			}

		}
		if (start > -1 && stop == -1) {
			++result;
		}
	}
	if (stop == -1) {
		return 0;
	}
	return result;
};


Test.assertEquals(lengthOfSequence([1, 1], 1), 2, 'Returns two when there are only two elements in the array');
Test.assertEquals(lengthOfSequence([1, 2, 3, 1], 1), 4, 'Returns four for an array of length four and the number to be searched at the boundaries');
Test.assertEquals(lengthOfSequence([-7, 5, 0, 2, 9, 5], 5), 5, 'Returns five');
Test.assertEquals(lengthOfSequence([-7, 6, 2, -7, 4], -7), 4, 'Returns four');
