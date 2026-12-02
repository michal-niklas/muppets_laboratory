function getCount(str) {
	var vowelsCount = 0;
	for (var i = 0; i < str.length; ++i)
		if ("aeiou".indexOf(str.charAt(i)) >= 0)
			++vowelsCount;
	return vowelsCount;
}

const chai = require("chai");
const assert = chai.assert;

describe("Case 1", function(){
    it ("should be defined", function(){
        assert.strictEqual(getCount("abracadabra"), 5)
    });
});
