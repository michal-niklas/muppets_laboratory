/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function getSplitLengthsShort(l) {
	var result = [0, 0, 0, 0, 0];
	var curIdx = 0;
	while (l > 0) {
		++result[curIdx];
		--l;
		++curIdx;
		if (curIdx > 4) {
			curIdx = 0;
		}
	}
	return result;
}


function getSplitLengths(l) {
	if (l < 12) {
		return getSplitLengthsShort(l);
	}
	var result = [];
	var nl = Math.ceil(l / 5);
	var ll = l - nl * 4;
	for (var i = 0; i < 4; ++i) {
		result.push(nl);
	}
	result.push(ll);
	return result;
}


var LETTERS_L = "abcdefghijklmnopqrstuvwxyz";
var LETTERS_U = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";

function getShiftedLetter(letters, newIdx) {
	while (newIdx < 0) {
		newIdx += letters.length;
	}
	return letters[newIdx % letters.length];
}



function shiftLetter(ch, shiftCnt) {
	var idxl = LETTERS_L.indexOf(ch);
	if (idxl >= 0) {
		return getShiftedLetter(LETTERS_L, idxl + shiftCnt);
	}
	var idxu = LETTERS_U.indexOf(ch);
	if (idxu >= 0) {
		return getShiftedLetter(LETTERS_U, idxu + shiftCnt);
	}
	return ch;
}


function shiftStr(s, shift) {
	var result = [];
	for (var i = 0; i < s.length; ++i) {
		result.push(shiftLetter(s[i], shift));
		++shift;
	}
	return result.join("");
}


function unshiftStr(s, shift) {
	var result = [];
	for (var i = 0; i < s.length; ++i) {
		result.push(shiftLetter(s[i], -shift));
		++shift;
	}
	return result.join("");
}


function movingShift(s, shift) {
	var sr = shiftStr(s, shift);
	var srl = getSplitLengths(s.length);
	var start = 0;
	var stop = 0;
	var result = [];
	for (var i = 0; i < srl.length; ++i) {
		stop += srl[i];
		result.push(sr.slice(start, stop));
		start = stop;
	}
	return result;
}


function demovingShift(arr, shift) {
	var s = arr.join("");
	return unshiftStr(s, shift);
}



function testSplitLength() {
	for (var i = 0; i < 20; ++i) {
		console.log(i + ": " + getSplitLengths(i));
	}
}



testSplitLength()


var u = "I should have known that you would have a perfect answer for me!!!";
var v = ["J vltasl rlhr ", "zdfog odxr ypw", " atasl rlhr p ", "gwkzzyq zntyhv", " lvz wp!!!"];
Test.assertSimilar(movingShift(u, 1), v);
Test.assertSimilar(demovingShift(v, 1), u);
