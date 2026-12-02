/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function getAllMethods(object) {
    return Object.getOwnPropertyNames(object).filter(function(property) {
        return typeof object[property] == 'function';
    });
}

// This code will run before the rocket starts
function fix_countdown() {
console.log("fix_countdown0");
console.log(Array.prototype);
console.log(Array.prototype.toString());
console.log(console.log(getAllMethods(Array.prototype)));
var a = [1, 2, 3];
console.log(a);
console.log(a.length);
console.log("---");
 for (var number in a) {
console.log(number);
 }
console.log("---");
 for (var i = 0; i < a.length; ++i) {
console.log(a[i]);
 }
console.log("---");

console.log("fix_countdown6");
}

// Jim's final countdown function;
// may not be changed any more.
// (It used to work the day before!)
function countdown() {
  console.log("countdown");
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

Test.assertEquals(countdown(),  "10, 9, 8, 7, 6, 5, 4, 3, 2, 1, Zero!")
