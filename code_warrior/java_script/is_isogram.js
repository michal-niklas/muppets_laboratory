var Test = require("code_warrior_test.js")

function isIsogram(str) {
	var sls = str.toLowerCase().split('');
	sls.sort();
	for (var i = 0; i < sls.length - 1; ++i) {
		if (sls[i] === sls[i + 1]) {
			return false;
		}
	}
	return true;
}


Test.assertSimilar( isIsogram("Dermatoglyphics"), true );
Test.assertSimilar( isIsogram("isogram"), true );
Test.assertSimilar( isIsogram("aba"), false, "same chars may not be adjacent" );
Test.assertSimilar( isIsogram("moOse"), false, "same chars may not be same case" );
Test.assertSimilar( isIsogram("isIsogram"), false );
Test.assertSimilar( isIsogram(""), true, "an empty string is a valid isogram" );
