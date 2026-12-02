// write the function isAnagram

function sortString(s){
	var arr = s.split('');
	var sorted = arr.sort();
	return sorted.join('');
}


var isAnagram = function(test, original) {
	var s1 = sortString(test.toLowerCase());
	var s2 = sortString(original.toLowerCase());
	return s1 == s2;
};

const { assert } = require('chai');

var Test = require("code_warrior_test.js");

describe("Tests", () => {
  it("test", () => {
Test.assertEquals(isAnagram("foefet", "toffee"), true, 'The word foefet is an anagram of toffee')
Test.assertEquals(isAnagram("Buckethead", "DeathCubeK"), true, 'The word Buckethead is an anagram of DeathCubeK')
Test.assertEquals(isAnagram("Twoo", "WooT"), true, 'The word Twoo is an anagram of WooT')

Test.assertEquals(isAnagram("dumble", "bumble"), false, 'Characters do not match for test case dumble, bumble')
Test.assertEquals(isAnagram("ound", "round"), false, 'Missing characters for test case ound, round')
Test.assertEquals(isAnagram("apple", "pale"), false, 'Same letters, but different count')
  });
});
