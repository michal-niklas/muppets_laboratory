/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function collatz(n){
	var step = 1;
	while (n > 1) {
		step += 1;
		if (n % 2 === 0) {
			n = n / 2;
		} else {
			n = n * 3 + 1;
		}
	}
	return step;
}

Test.assertEquals(collatz(20), 8);
Test.assertEquals(collatz(15), 18);
