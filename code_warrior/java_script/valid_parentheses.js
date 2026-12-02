/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function validParentheses(parens){
	var level = 0;
	for (var i = 0; i < parens.length; ++i) {
		var ch = parens.charAt(i);
		if (ch === "(") {
			++level;
		}
		else if (ch === ")") {
			--level;
			if (level < 0) {
				return false;
			}
		}
	}
	return level === 0;
}


Test.assertEquals(validParentheses( "()" ), true);
Test.assertEquals(validParentheses( "())" ), false);
