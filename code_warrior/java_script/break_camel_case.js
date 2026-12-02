// complete the function
function solution(string) {
	let result = "";
	for (let letter of string)
		{
		if (letter == letter.toUpperCase())
			result += ' ';
		result += letter;
		}
    return result;
}

const { assert } = require('chai');

describe("Tests", () => {
  it("test", () => {
Test.assertEquals(solution('camelCasing'), 'camel Casing', 'Unexpected result')
Test.assertEquals(solution('camelCasingTest'), 'camel Casing Test', 'Unexpected result')

});
});
