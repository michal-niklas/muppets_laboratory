/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function Counter() {
	this.counter = 0;
}

Counter.prototype.incr = function() {
	this.counter += 1;
	return this.counter;
}


Counter.prototype.valueOf = function(){
    return this.counter;
}


var c = new Counter();
Test.assertEquals(c.incr(), 1); // counter is now at 1
Test.assertEquals(c + 1, 2); // 2
Test.assertEquals(c > 1, false);
Test.assertEquals(c > 0, true);
Test.assertEquals(c == 1, true)
Test.assertEquals(Math.sqrt(c), 1)
