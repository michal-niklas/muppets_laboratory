"use strict";

var Test = require("code_warrior_test.js");


function comfortable_word(word) {
	let left = 'qwertasdfgzxcvb'
	let right = 'yuiophjklnm'
	let last_side = '?';
	let side = '';
	if (word.length > 1) {
		for (let c of word) {
			if (left.indexOf(c) >= 0)
				side = 'l';
			else if (right.indexOf(c) >= 0)
				side = 'r';
			else
				side = '?';
			if (side === last_side)
				return false;
			last_side = side;
		}
	}
	return true;
}


function test()
{
    let word = 'yams';
    Test.assertEquals(comfortable_word(word), true, `${word} is a comfortable word!`);
    word = 'test';
    Test.assertEquals(comfortable_word(word), false, `${word} is NOT a comfortable word!`);
}


test();
