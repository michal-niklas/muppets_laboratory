/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


// This code will run before the rocket starts
function fix_countdown() {
	console.log(Array.prototype);
	delete Array.prototype.Dammit;
	console.log(Array.prototype);
}

// Jim's final countdown function;
// may not be changed any more.
// (It used to work the day before!)
function countdown() {
  var ret = "";
  var numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
  for (var number in numbers) {
    if (ret) ret += ", ";
    if (number < 10)
      number = 10 - number;
    else if (number == 10)
      number = "Zero";
    ret += number;
  }
  ret += "!";
  return ret;
}


fix_countdown();

Test.assertEquals(countdown(), "10, 9, 8, 7, 6, 5, 4, 3, 2, 1, Zero!");

