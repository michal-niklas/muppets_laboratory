/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function spread(func, args) {
	console.log('args=[' + args + ']')
	return func(args);
}

var r = spread(function(x, y) {return x + y}, [1, 2]);
console.log('r=[' + r + ']')
Test.assertEquals(r, 3);
// Equivalent: (function(x,y){return x+y})(1,2)
