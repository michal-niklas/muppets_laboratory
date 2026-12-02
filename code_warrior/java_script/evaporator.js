/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function evaporator(content, evap_per_day, threshold) {
	var r = 0;
	var content_min = content * threshold / 100.0;
	while (content >= content_min) {
		r += 1;
		var loss = content * evap_per_day / 100.0;
		content -= loss;
	}
	return r;
}

Test.assertEquals(evaporator(10, 10, 10), 22);
