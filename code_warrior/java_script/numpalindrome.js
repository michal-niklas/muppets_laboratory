/*jslint node: true */

"use strict";

var Test = require("code_warrior_test.js");

function palindrome(num)
	{
	if (typeof num !== 'number')
		return "Not valid";
	if (num < 0)
		return "Not valid";
	var s = num.toString();
	var l = s.length - 1;
	var i = 0;
	while (i < l)
		{
		if (s.charAt(i) != s.charAt(l))
			return false;
		i += 1;
		l -= 1;
		}
	return true;
	}

Test.assertEquals(palindrome(1),true);
Test.assertEquals(palindrome(12),false);
Test.assertEquals(palindrome(121),true);
Test.assertEquals(palindrome(1221),true);
Test.assertEquals(palindrome(123322),false);
Test.assertEquals(palindrome("ACCDDCCA"),"Not valid");
Test.assertEquals(palindrome("1221"),"Not valid");
Test.assertEquals(palindrome(-450),"Not valid");
