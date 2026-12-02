/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function solution(str){
	var result = [];
	for (var i = 0; i < str.length; i += 2) {
		result.push(str.substring(i, i + 2));
	}
	var last_elem = result.pop();
	if (last_elem.length < 2) {
		last_elem = last_elem + "_";
	}
	result.push(last_elem);
	return result;
}


Test.assertSimilar(solution('abc'), ['ab', 'c_']);
Test.assertSimilar(solution('abcdef'), ['ab', 'cd', 'ef']);
