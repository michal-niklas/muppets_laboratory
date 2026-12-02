/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function validISBN10(isbn) {
	if (isbn.length !== 10) {
		return false;
	}
	var r = 0;
	for (var i = 0; i < 9; ++i) {
		r += parseInt(isbn.charAt(i)) * (i + 1);
	}
	if (isbn.charAt(9) === 'X') {
		r += 10 * 10;
	} else {
		r += parseInt(isbn.charAt(i)) * 10;
	}
	return r % 11 === 0;
}


Test.assertEquals(validISBN10('1112223339'), true);
Test.assertEquals(validISBN10('1234554321'), true);
Test.assertEquals(validISBN10('1234512345'), false);
