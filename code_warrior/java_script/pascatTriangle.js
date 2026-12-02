/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

//return a flat array representing the values of Pascal's Triangle to the n-th level
function pascalsTriangle(n) {
	var result = [1];
	if (n < 2) {
		return result;
	}
	if (n === 2) {
		return [1, 1, 1];
	}
	var result = [1, 1, 1]
	var lastRow = [1, 1];
	for (var i = 3; i <= n; ++i) {
		var newRow = [1];
		for (var j = 0; j < lastRow.length - 1; ++j) {
			var newV = lastRow[j] + lastRow[j + 1];
			newRow.push(newV);
		}
		newRow.push(1);
		result = result.concat(newRow);
		lastRow = newRow;
	}
	return result;
}


Test.assertSimilar(pascalsTriangle(0), [1]);
Test.assertSimilar(pascalsTriangle(1), [1]);
Test.assertSimilar(pascalsTriangle(2), [1, 1, 1]);
Test.assertSimilar(pascalsTriangle(3), [1, 1, 1, 1, 2, 1]);
Test.assertSimilar(pascalsTriangle(4), [1, 1, 1, 1, 2, 1, 1, 3, 3, 1]);
