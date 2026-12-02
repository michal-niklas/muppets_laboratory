/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function shortenBy(line, markers) {
	var result = line;
	for (var i in markers) {
		var marker = markers[i];
		var p = result.indexOf(marker);
		if (p >= 0) {
			result = result.substring(0, p);
		}
	}
	result = result.trimRight();
	return result;
}


function solution(input, markers){
	var result = [];
	var lines = input.split("\n");
	for (var i in lines) {
		result.push(shortenBy(lines[i], markers));
	}
	return result.join("\n");
}


Test.assertEquals(solution("apples, pears # and bananas\ngrapes\nbananas !apples", ["#", "!"]), "apples, pears\ngrapes\nbananas");
