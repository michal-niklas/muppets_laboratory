/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function cookingTime(eggs) {
	if (eggs < 1) {
		return 0;
	}
	var r = Math.floor(eggs / 8) * 5;
	if (eggs % 8 > 0) {
		r += 5;
	}
	return r;
}

Test.assertEquals(cookingTime(0), 0, '0 eggs');
Test.assertEquals(cookingTime(5), 5, '5 eggs');
Test.assertEquals(cookingTime(8), 5, '8 eggs');
Test.assertEquals(cookingTime(9), 10, '9 eggs');
Test.assertEquals(cookingTime(10), 10, '10 eggs');
