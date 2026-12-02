/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function groupByCommas(n) {
	var r = n.toString();
	for (var i = r.length - 3; i > 0; i -= 3)
		r = r.substring(0, i) + "," + r.substring(i);
	return r;
}

Test.assertEquals(groupByCommas(1), '1');
Test.assertEquals(groupByCommas(10), '10');
Test.assertEquals(groupByCommas(100), '100');
Test.assertEquals(groupByCommas(1000), '1,000');
Test.assertEquals(groupByCommas(10000), '10,000');
Test.assertEquals(groupByCommas(100000), '100,000');
Test.assertEquals(groupByCommas(1000000), '1,000,000');
Test.assertEquals(groupByCommas(35235235), '35,235,235');
