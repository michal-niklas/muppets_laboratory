var Test = require("code_warrior_test.js");

function pred_test(v) {
	return v > 10.0;
}



function deleteValues(array, pred) {
	for(var i = array.length; i >= 0; i--) {
		if (pred(array[i])) {
			array.splice(i, 1);
		}
	}
	return array;
}

var nrs = [1, 2, 3, 4, 5, 9, 10, 11, 12, 15, 100, 200];
Test.assertSimilar(deleteValues(nrs, pred_test), [1, 2, 3, 4, 5, 9, 10]);
