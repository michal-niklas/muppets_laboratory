/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

var DAYNAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];


function leadingZeroes(input, requiredLength) {
	var result = "00000000000" + input;
	while (result.length < requiredLength) {
		result = "00000000000" + result;
	}
	return result.slice(-requiredLength);
}


// Will always receive the date in dd-mm-yyyy format. i.e: 01-02-5
function getGoodOldDay(input){
	var arr = input.split("-");
	var d = leadingZeroes(arr[0], 2);
	var m = leadingZeroes(arr[1], 2);
	var y = leadingZeroes(arr[2], 4);
	var ds = y + "-" + m + "-" + d;
	var dd = new Date(ds);
	return DAYNAMES[dd.getDay()];
}



var result = getGoodOldDay('19-11-0017'); // Sunday the 19th of November 17
Test.assertEquals(result, 'Sunday', 'WHEN passing "19-11-0017" THEN day of the Week should be Sunday but instead it was ' + result);

result = getGoodOldDay('5-7-53'); // Saturday the 5th of July 53
Test.assertEquals(result, 'Saturday', 'WHEN passing "5-7-53" THEN day of the Week should be Saturday but instead it was ' + result);
