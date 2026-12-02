var Test = require("code_warrior_test.js")

function decodeBitLetter(bit_letter) {
	return String.fromCharCode(parseInt(bit_letter, 2));
}

function decodeBinPass(bits_arr) {
	var bin_letters = bits_arr.split(' ')
	var letters = []
	for (let bit_letter of bin_letters)
		letters.push(decodeBitLetter(bit_letter))
	return letters.join('');
}

function decodePass( passArr, bin ){
	var bits_pass = decodeBinPass(bin)
	for (let s of passArr)
		if (s === bits_pass)
			return s
	return false;
}

Test.assertEquals(decodePass(['password123', 'admin', 'admin1'], '01110000 01100001 01110011 01110011 01110111 01101111 01110010 01100100 00110001 00110010 00110011'), 'password123');
Test.assertEquals(decodePass(['password321', 'admin', 'admin1'], '01110000 01100001 01110011 01110011 01110111 01101111 01110010 01100100 00110001 00110010 00110011'), false);
Test.assertEquals(decodePass(['password456', 'pass1', 'test12'], '01110000 01100001 01110011 01110011 01110111 01101111 01110010 01100100 00110001 00110010 00110011'), false);
