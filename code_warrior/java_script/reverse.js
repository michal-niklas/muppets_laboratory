var Test = require("code_warrior_test.js");


reverse = function(array) {
	var r = [];
	for (i = array.length - 1; i >= 0; --i)
		r.push(array[i]);
	return r;
};

Test.assertSimilar( reverse([1,2,3]), [3,2,1] );
Test.assertSimilar( reverse([1,null,14,"two"]), ["two",14,null,1] );
