function multiply_char(c, n) {
	let uc = c.toUpperCase();
	let lc = c.toLowerCase();
	let result = "" + uc;
	for (let i = 0; i < n; ++i)
		result += lc;
	return result;
}



function accum(s) {
	let result = "";
	for (let i = 0; i < s.length; ++i)
		{
		if (i > 0)
			result += "-";
		result += multiply_char(s.charAt(i), i);
		}
	return result;
}
