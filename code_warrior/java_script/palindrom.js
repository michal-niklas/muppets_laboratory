/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function reverseStr(txt) {
	return txt.split("").reverse().join("");
}


function isPalindrome(txt){
	var t2 = reverseStr(txt);
	return (txt === t2);
}


function getPalindrome(text){
	for (var i = 1; i < text.length; ++i) {
		var rest = reverseStr(text.substring(0, i));
		var t2 = text + rest;
		if (isPalindrome(t2)) {
			return t2;
		}
	}
}

function makePalindrome(text){
	if (isPalindrome(text)) {
		return text;
	}
	var p1 = getPalindrome(text);
	var p2 = getPalindrome(reverseStr(text));
	if (p2.length < p1.length) {
		return p2;
	}
	return p1;
}



Test.assertEquals(makePalindrome('a'), 'a');
Test.assertEquals(makePalindrome('radar'), 'radar');
Test.assertEquals(makePalindrome('racecar'), 'racecar');

Test.assertEquals(makePalindrome('ab'), 'aba');
Test.assertEquals(makePalindrome('abb'), 'abba');
Test.assertEquals(makePalindrome('abc'), 'abcba');
Test.assertEquals(makePalindrome('rad'), 'radar');
Test.assertEquals(makePalindrome('race'), 'racecar');

Test.assertEquals(makePalindrome('noontaxes'), 'sexatnoontaxes');
