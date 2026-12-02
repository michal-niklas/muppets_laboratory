/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");


function BloomFilter(arraySize /*, hashFn1, hashFn2, hashFn3, ... */) {
	// Initialize
	this.arraySize = arraySize;
	this.booleanArray = [];
	var i;
	for (i = 0; i < this.arraySize; ++i) {
		this.booleanArray.push(false);
	}
	this.hashFunctions = [];
	for (i = 1; i < arguments.length; ++i) {
		this.hashFunctions.push(arguments[i]);
	}
}

BloomFilter.prototype.add = function(str) {
	for (var i = 0; i < this.hashFunctions.length; ++i) {
		var n = this.hashFunctions[i](str);
		this.booleanArray[n % this.booleanArray.length] = true;
	}
};

BloomFilter.prototype.check = function(str) {
	for (var i = 0; i < this.hashFunctions.length; ++i) {
		var n = this.hashFunctions[i](str);
		if (!this.booleanArray[n % this.booleanArray.length]) {
			return false;
		}
	}
	return true;
};


BloomFilter.prototype.check_ = function(str) {
	var r = this.check_internal(str);
	console.log('check: ' + str + '; r=' + r);
	return r;
}



// very poor hash function
function xorHash(str) {
  var val = 0;
  for (var i = 0; i < str.length; ++i) {
    val ^= str.charCodeAt(i);
  }
  return val;
}

// very poor hash function
function addHash(str) {
  var val = 0;
  for (var i = 0; i < str.length; ++i) {
    val += str.charCodeAt(i);
  }
  return val;
}



var bloom = new BloomFilter(64, xorHash, addHash);
bloom.add('Alice');
Test.expect(bloom.check('Alice') === true, 'Alice believed to be nice.', 0);
Test.expect(bloom.check('Bob') !== true, 'Bob was not nice.');

var bloom = new BloomFilter(1, xorHash, addHash);
bloom.add('Alice');
Test.expect(bloom.check('Alice') === true, 'Alice believed to be nice.');
Test.expect(bloom.check('Bob') === true, 'Bob believed to be nice.');
