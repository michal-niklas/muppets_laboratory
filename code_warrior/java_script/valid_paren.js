/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function validParentheses(parens){
	var stack = [];
	for (var i = 0; i < parens.length; ++i){
		var ch = parens.charAt(i);
		if (ch === "(") {
			stack.push(ch);
		}
		else if (ch === ")") {
			if (stack.length < 1) {
				return false;
			}
		stack.pop();
		}
	}
	return stack.length === 0;
}



Test.assertEquals(validParentheses( "()" ), true);
Test.assertEquals(validParentheses( "())" ), false);
