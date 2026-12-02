/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function formatTimePart(n) {
	return ("0" + n).slice(-2);
}

function humanReadable(seconds) {
	var mm = Math.floor(seconds / 60);
	var ss = seconds % 60;
	var hh = Math.floor(mm / 60);
	mm = mm % 60;
	return formatTimePart(hh) + ":" + formatTimePart(mm) + ":" + formatTimePart(ss);
}


Test.assertEquals(humanReadable(0), '00:00:00', 'humanReadable(0)');
Test.assertEquals(humanReadable(5), '00:00:05', 'humanReadable(5)');
Test.assertEquals(humanReadable(60), '00:01:00', 'humanReadable(60)');
Test.assertEquals(humanReadable(86399), '23:59:59', 'humanReadable(86399)');
Test.assertEquals(humanReadable(359999), '99:59:59', 'humanReadable(359999)');
