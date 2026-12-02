/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

var LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";


function caesarEncrypt(s, shift) {
	var result = [];
	for (var i = 0; i < s.length; ++i) {
		var ch = s.charAt(i).toUpperCase();
		var idx = LETTERS.indexOf(ch);
		if (idx < 0) {
			result.push(ch);
		}
		else {
			idx += shift;
			idx = idx % LETTERS.length;
			if (idx < 0) {
				idx += LETTERS.length;
			}
			result.push(LETTERS.charAt(idx));
		}
	}
	return result.join("");
}


function caesarEncode(s) {
	return caesarEncrypt(s, this.shift);
}


function caesarDecode(s) {
	return caesarEncrypt(s, -this.shift);
}


var CaesarCipher = function (shift) {
	this.shift = shift;
	this.encode = caesarEncode;
	this.decode = caesarDecode;
};

var c = new CaesarCipher(5); // creates a CipherHelper with a shift of five
Test.assertEquals(c.encode('Codewars'), 'HTIJBFWX');
Test.assertEquals(c.decode('BFKKQJX'), 'WAFFLES');
