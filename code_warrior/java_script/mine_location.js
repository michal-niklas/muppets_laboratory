/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function mineLocation(field) {
	for (var j = 0; j < field.length; ++j) {
		for (var i = 0; i < field[j].length; ++i) {
			if (field[j][i] === 1) {
				return [j, i];
			}
		}
	}
}


Test.assertSimilar(mineLocation([ [1, 0], [0, 0] ]), [0, 0]);
Test.assertSimilar(mineLocation([ [1, 0, 0], [0, 0, 0], [0, 0, 0] ]), [0, 0]);
Test.assertSimilar(mineLocation([ [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0] ]), [2, 2]);
