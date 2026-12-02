/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

Array.prototype.removeValue = function(thing) {
	var removed = 0;
	for (var i = this.length; i >=0; --i) {
		if (this[i] === thing) {
			this.splice(i, 1);
			++removed;
		}
	}
	if (this.length < 1 || removed < 1) {
		return false;
	}
	return this;
};


var arr = [1, 2, 3, 1];
Test.assertSimilar(arr.removeValue(2), [1, 3, 1]);
