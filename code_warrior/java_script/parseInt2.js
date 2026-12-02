/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

var TABLE_NUMBERS = {
	"zero": 0,
	"one": 1,
	"two": 2,
	"three": 3,
	"four": 4,
	"five": 5,
	"six": 6,
	"seven": 7,
	"eight": 8,
	"nine": 9,
	"ten": 10,
	"eleven": 11,
	"twelve": 12,
	"thirteen": 13,
	"fourteen": 14,
	"fiveteen": 15,
	"sixteen": 16,
	"seventeen": 17,
	"eightteen": 18,
	"nineteen": 19,

	"twenty": 20,
	"thirty": 30,
	"forty": 40,
	"fifty": 50,
	"sixty": 60,
	"seventy": 70,
	"eighty": 80,
	"ninety": 90,

	"hundred": 100,
	"thousand": 1000,
	"million": 1000000
};


function parseInt(string) {
	var bigPart = 0;
	var result = 0;
	var s = string.toLowerCase();
	s = s.replace(/ and /g, " ");
	s = s.replace(/[^a-z]+/g, " ");
	var arr = s.split(" ");
	for (var i in arr) {
		var x = TABLE_NUMBERS[arr[i]];
		if (x === 100) {
			result *= x;
		}
		else if (x > 100) {
			if (bigPart > x) {
				bigPart += result;
				bigPart *= x;
			} else {
				bigPart += x * result;
			}
			result = 0;
		} else {
			result += x;
		}
	}
	return bigPart + result;
}


Test.assertEquals(parseInt('one'), 1);
Test.assertEquals(parseInt('twenty'), 20);
Test.assertEquals(parseInt('two-hundred forty-six'), 246);
Test.assertEquals(parseInt('seven hundred eighty-three thousand nine hundred and nineteen'), 783919);
Test.assertEquals(parseInt('twenty-six thousand three hundred and fifty-nine'), 26359);
