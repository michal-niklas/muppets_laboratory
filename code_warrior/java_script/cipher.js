/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function VigenèreCipher(key, abc) {
	this.key = key;
	this.alphabet = abc;

	this.getEncoded = function (ch, i) {
		var o1 = this.alphabet.indexOf(ch);
		if (o1 < 0) {
			return ch;
		} else {
			var p2 = i % this.key.length;
			var o2 = this.alphabet.indexOf(this.key.charAt(p2));
			return this.alphabet.charAt((o1 + o2) % this.alphabet.length);
		}
	};

	this.getDecoded = function (ch, i) {
		var o1 = this.alphabet.indexOf(ch);
		if (o1 < 0) {
			return ch;
		} else {
			var p2 = i % this.key.length;
			var o2 = this.alphabet.indexOf(this.key.charAt(p2));
			var idx2 = o1 -o2;
			if (idx2 < 0) {
				idx2 += this.alphabet.length;
			}
			return this.alphabet.charAt(idx2);
		}
	};


	this.encode = function (str) {
		var result = "";
		for (var i = 0; i < str.length; ++i) {
			result += this.getEncoded(str.charAt(i), i);
		}
		return result;
	};

	this.decode = function (str) {
		var result = "";
		for (var i = 0; i < str.length; ++i) {
			result += this.getDecoded(str.charAt(i), i);
		}
		return result;
	};
}

function test() {
	var abc, key;
	abc = "abcdefghijklmnopqrstuvwxyz";
	key = "password";
	var c = new VigenèreCipher(key, abc);

	Test.assertEquals(c.encode("CODEWARS"), "CODEWARS");
	Test.assertEquals(c.encode("codewars"), "rovwsoiv");
	Test.assertEquals(c.encode("srawedoc"), "hrsoarff");

	Test.assertEquals(c.decode("CODEWARS"), "CODEWARS");
	Test.assertEquals(c.decode("rovwsoiv"), "codewars");
	Test.assertEquals(c.decode("hrsoarff"), "srawedoc");

}


test();
