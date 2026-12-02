public class mumbling {

	public static String multiply_char(char c, int n) {
		char uc = Character.toUpperCase(c);
		char lc = Character.toLowerCase(c);
		String result = "" + uc;
		for (int i = 0; i < n; ++i)
			result += lc;
		return result;
	}
	
    
	public static String accum(String s) {
		String result = "";
		for (int i = 0; i < s.length(); ++i)
			{
			if (i > 0)
				result += "-";
			result += multiply_char(s.charAt(i), i);
			}
		return result;
    }


public static boolean test_accum(String str, String expected)
{
	String r = accum(str);
    System.out.println("accum(" + str + ")\t");
    if (r.equals(expected))
    {
        System.out.println("ok\n");
        return true;
    }
    System.out.println("ERROR r=\n" + r + "\nexpected=\n" + expected + "\n");
    return false;
}


	public static void main(String[] args)
	{
	test_accum("ZpglnRxqenU", "Z-Pp-Ggg-Llll-Nnnnn-Rrrrrr-Xxxxxxx-Qqqqqqqq-Eeeeeeeee-Nnnnnnnnnn-Uuuuuuuuuuu");
	test_accum("NyffsGeyylB", "N-Yy-Fff-Ffff-Sssss-Gggggg-Eeeeeee-Yyyyyyyy-Yyyyyyyyy-Llllllllll-Bbbbbbbbbbb");
	}

    
}
