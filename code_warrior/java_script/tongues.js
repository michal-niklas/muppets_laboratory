/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

// 'a' 'i' 'y' 'e' 'o' 'u - 3
// b' 'k' 'x' 'z' 'n' 'h' 'd' 'c' 'w' 'g' 'p' 'v' 'j' 'q' 't' 's' 'r' 'l' 'm' 'f - 10

var VOWELS_L = "aiyeou";
var VOWELS_U = VOWELS_L.toUpperCase();

var CONSONANTS_L = "bkxznhdcwgpvjqtsrlmf";
var CONSONANTS_U = CONSONANTS_L.toUpperCase();


function checkLetter(ch, letters, shiftCnt) {
	var idx = letters.indexOf(ch);
	if (idx < 0) {
		return undefined;
	}
	idx += shiftCnt;
	idx = idx % letters.length;
	return letters.charAt(idx);
}



function tongueLetter(ch) {
	var ch2;
	ch2 = checkLetter(ch, CONSONANTS_L, 10);
	if (ch2 !== undefined) {
		return ch2;
	}
	ch2 = checkLetter(ch, VOWELS_L, 3);
	if (ch2 !== undefined) {
		return ch2;
	}
	ch2 = checkLetter(ch, CONSONANTS_U, 10);
	if (ch2 !== undefined) {
		return ch2;
	}
	ch2 = checkLetter(ch, VOWELS_U, 3);
	if (ch2 !== undefined) {
		return ch2;
	}
	return ch;
}


function tongues(code) {
	var result = [];
	for (var i = 0; i < code.length; ++i) {
		result.push(tongueLetter(code.charAt(i)));
	}
	return result.join("");
}




Test.assertEquals(tongues("Ita dotf ni dyca nsaw ecc."), "One ring to rule them all.");
